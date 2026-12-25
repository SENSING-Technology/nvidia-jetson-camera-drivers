#!/usr/bin/env python3
"""SGX SIPL JSON configuration generator.

Generate a ready-to-use nvsipl_camera platform configuration JSON from the
module catalog in camera_models.csv and the existing templates under
the selected platform folder in query/.

Interactive workflow:
  1. Select configuration mode:
       - Single-type mode: select one camera module model; all selected CAM
         ports use the same module and settings.
       - Mixed mode: select a module model (or leave empty) for each CAM port.
  2. Select the module model and variant (resolution / frame rate).
  3. Select trigger mode per port, EMB output, and output file path.
  4. If modules on the same MAX96712 require different internal FSYNC
     frequencies (30Hz vs 60Hz), select the controller-wide frequency;
     if all modules on that controller match, no prompt is shown.

Rules enforced by this script:
  - MONO modules may be connected to any CAM port (CAM0 through CAM7).
  - STEREO modules may only be connected to CAM0, CAM2, CAM4, or CAM6; the
    adjacent odd port (CAM1, CAM3, CAM5, or CAM7) must remain empty.
  - RAW modules keep required EMB.
  - YUV modules marked switchable in the catalog support toggling EMB.
    Other YUV modules do not support EMB and stay disabled.

Options:
  --trigger I|E     Set every selected port to internal (I) or external (E)
                    trigger. If omitted, the script prompts for each port.
  --embstatus en|dis
                    en: turn EMB on for every module that supports EMB.
                    dis: turn EMB off for every module that supports EMB.
                    If omitted, the script prompts for switchable modules.
  -o, --output PATH Write the generated JSON to PATH.
  --help            Show this help message in American English.

Examples:
  python3 SGX-SIPL-JSON-SET.py --trigger E --embstatus en -o s36_ext_emb.json
  python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o custom.json
  python3 SGX-SIPL-JSON-SET.py
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import os
import re
import shlex
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
PLATFORMS = {"orin": ("sg8a_agon_g2y_a1", "GH", 10), "thor": ("trd1_g2a", "AB", 12)}
available = [k for k, (folder, _, _) in PLATFORMS.items() if (ROOT / "query" / folder).is_dir()]
BOARD = available[0] if len(available) == 1 else os.environ.get("SIPL_BOARD", "orin")
if BOARD not in available:
    raise SystemExit("Set SIPL_BOARD to orin or thor and check the package query directory")
folder, UPPER_PORT, UPPER_BUS = PLATFORMS[BOARD]
QUERY_DIR = ROOT / "query" / folder
CSV_PATH = ROOT / "camera_models.csv"

FSYNC_INTERNAL = "osc_manual"
FSYNC_EXTERNAL = "external"

EMB_ON = "on"
EMB_OFF = "off"
EMB_REQUIRED = "required"
EMB_UNSUPPORTED = "unsupported"

REQUIRED_COLUMNS = (
    "Module Model",
    "type",
    "input_format",
    "module_driver",
    "template_file",
    "preset",
    "serializer",
    "serializer_i2c",
    "link_mode",
    "fsync_mode",
    "phy_mode",
    "dphy_rate",
    "sensor_name",
    "sensor_i2c",
    "width",
    "height",
    "fps",
    "emb_mode",
)

TRIGGER_VALUES = {
    "I": "internal",
    "INTERNAL": "internal",
    "E": "external",
    "EXTERNAL": "external",
}

EMB_MODE_DESCRIPTIONS = {
    "switchable": "EMB can be turned on or off",
    "required": "RAW module: EMB is required and kept enabled",
    "unsupported": "YUV module without EMB support: EMB stays off",
}


class ConfigError(Exception):
    pass


@dataclass
class Selection:
    cam: int
    row: dict[str, str]
    trigger: str
    emb_decision: str
    group: int = 0
    vc_offset: int = 0


# ---------------------------------------------------------------------------
# Catalog and template loading
# ---------------------------------------------------------------------------

def load_catalog() -> tuple[list[dict[str, str]], dict[str, list[dict[str, str]]]]:
    if not CSV_PATH.is_file():
        raise ConfigError(f"CSV catalog not found: {CSV_PATH}")
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        raw_rows = list(reader)
    if not raw_rows:
        raise ConfigError(f"CSV catalog is empty: {CSV_PATH}")

    rows: list[dict[str, str]] = []
    for raw in raw_rows:
        row = {
            (k.strip() if k else k): (v.strip() if isinstance(v, str) else v)
            for k, v in raw.items()
        }
        if not row.get("Module Model"):
            continue
        rows.append(row)

    missing = [col for col in REQUIRED_COLUMNS if col not in rows[0]]
    if missing:
        raise ConfigError("CSV catalog is missing required columns: " + ", ".join(missing))

    grouped: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        grouped.setdefault(row["Module Model"], []).append(row)
    return rows, grouped


class TemplateStore:
    def __init__(self, query_dir: Path) -> None:
        self.query_dir = query_dir
        self.docs: dict[str, dict[str, Any]] = {}

    def doc(self, template_file: str) -> dict[str, Any]:
        if template_file not in self.docs:
            path = self.query_dir / template_file
            if not path.is_file():
                raise ConfigError(f"Template file not found: {path}")
            try:
                self.docs[template_file] = json.loads(path.read_text(encoding="utf-8-sig"))
            except json.JSONDecodeError as exc:
                raise ConfigError(f"Invalid JSON template {path}: {exc}") from exc
        return self.docs[template_file]

    def module_config(self, row: dict[str, str]) -> dict[str, Any]:
        doc = self.doc(row["template_file"])
        preset = row["preset"]
        for cfg in doc.get("cameraConfigs", []):
            if cfg.get("name") == preset and cfg.get("sensorInfo"):
                return cfg
        raise ConfigError(
            f"Preset '{preset}' was not found in template {row['template_file']}"
        )


# ---------------------------------------------------------------------------
# Interactive helpers
# ---------------------------------------------------------------------------

def ask(prompt: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default not in (None, "") else ""
    try:
        answer = input(f"{prompt}{suffix}: ").strip()
    except EOFError:
        print()
        raise ConfigError("Input ended before the configuration was complete")
    if not answer and default is not None:
        return default
    return answer


def ask_yes_no(prompt: str, default_yes: bool = True) -> bool:
    default = "Y" if default_yes else "N"
    while True:
        answer = ask(f"{prompt} [Y/N]", default=default).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter Y or N.")


def format_variant(row: dict[str, str]) -> str:
    fps = float(row["fps"])
    fps_text = f"{fps:g}"
    return (
        f"{row['width']}x{row['height']} @ {fps_text} fps, "
        f"{row['input_format']}, {row['type']}, "
        f"EMB={row['emb_mode']}, preset={row['preset']}"
    )


def print_model_catalog(grouped: dict[str, list[dict[str, str]]]) -> None:
    print("\nAvailable camera modules:")
    for idx, (model, variants) in enumerate(grouped.items(), start=1):
        variant = variants[0]
        if len(variants) == 1:
            detail = format_variant(variant)
        else:
            options = "; ".join(
                f"{v['width']}x{v['height']}@{float(v['fps']):g}fps"
                for v in variants
            )
            detail = f"{variant['type']}, {len(variants)} variants ({options})"
        print(f"  {idx:2d}. {model:<32} {detail}")


def select_model(
    grouped: dict[str, list[dict[str, str]]],
    allow_empty: bool = False,
    prompt: str = "Select a module model",
) -> str | None:
    models = list(grouped.keys())
    while True:
        raw = ask(prompt + (" (empty to skip)" if allow_empty else ""), default="")
        text = raw.strip()
        if not text:
            if allow_empty:
                return None
            print("Please select a module model.")
            continue
        if allow_empty and text.lower() in ("0", "-", "none", "empty"):
            return None
        if text.isdigit():
            idx = int(text)
            if 1 <= idx <= len(models):
                return models[idx - 1]
            print(f"Please enter a number from 1 to {len(models)}.")
            continue
        match = next((m for m in models if m.lower() == text.lower()), None)
        if match:
            return match
        print(f"Unknown model '{text}'. Enter a number or exact model name.")


def select_variant(model: str, variants: list[dict[str, str]]) -> dict[str, str]:
    if len(variants) == 1:
        print(f"Selected {model}: {format_variant(variants[0])}")
        return variants[0]
    print(f"\nAvailable variants for {model}:")
    for idx, row in enumerate(variants, start=1):
        print(f"  {idx}. {format_variant(row)}")
    while True:
        raw = ask("Select variant number", default="1").strip()
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= len(variants):
                return variants[idx - 1]
        lowered = raw.lower()
        for row in variants:
            candidate = f"{row['width']}x{row['height']}".lower()
            fps_value = float(row["fps"])
            fps_text = f"{fps_value:g}".lower()
            if lowered in (candidate, fps_text, row["preset"].lower()):
                if lowered == fps_text:
                    same_fps = [v for v in variants if abs(float(v["fps"]) - fps_value) < 1e-6]
                    if len(same_fps) != 1:
                        continue
                return row
        print(f"Please enter a number from 1 to {len(variants)}.")


def prompt_trigger(cam: int) -> str:
    while True:
        raw = ask(f"CAM{cam} trigger [I=internal, E=external]", default="I").strip().upper()
        if raw in TRIGGER_VALUES:
            return TRIGGER_VALUES[raw]
        print("Please enter I or E.")


def decide_emb(row: dict[str, str], global_embstatus: str | None) -> str:
    emb_mode = row["emb_mode"]
    if emb_mode == "required":
        return EMB_REQUIRED
    if emb_mode == "unsupported":
        return EMB_UNSUPPORTED

    if global_embstatus == "en":
        return EMB_ON
    if global_embstatus == "dis":
        return EMB_OFF

    if ask_yes_no("Enable EMB for this module? [Y=on, N=off]", default_yes=True):
        return EMB_ON
    return EMB_OFF


def parse_port_list(text: str, allowed: list[int]) -> list[int]:
    if not text or text.strip().lower() == "all":
        return list(allowed)
    ports: list[int] = []
    for token in re.split(r"[\s,;]+", text.strip()):
        if not token:
            continue
        if not token.isdigit():
            raise ValueError(f"Invalid CAM port '{token}'")
        port = int(token)
        if port not in allowed:
            raise ValueError(f"CAM{port} is not allowed for this module")
        if port not in ports:
            ports.append(port)
    if not ports:
        raise ValueError("No CAM port selected")
    return sorted(ports)


# ---------------------------------------------------------------------------
# JSON document construction
# ---------------------------------------------------------------------------

def sanitize_name(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")
    return cleaned or "CAMERA"


def collect_image_sensors(
    selections: list[Selection], store: TemplateStore
) -> list[dict[str, Any]]:
    sensors_out: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()

    for sel in selections:
        row = sel.row
        template_doc = store.doc(row["template_file"])
        sensor_name = row["sensor_name"].lower()
        for entry in template_doc.get("imageSensors", []):
            if str(entry.get("name", "")).lower() != sensor_name:
                continue
            key = (
                str(entry.get("name", "")),
                str(entry.get("description", "")),
                str(entry.get("i2cAddress", "")),
            )
            if key in seen:
                continue
            seen.add(key)

            item = copy.deepcopy(entry)
            if sel.trigger == "external":
                item["isTriggerModeEnabled"] = True

            if row["emb_mode"] == "switchable":
                emb_on = sel.emb_decision == EMB_ON
                for vc in item.get("virtualChannels", []):
                    vc["embeddedTopLines"] = 1 if emb_on else 0
                    vc["embeddedBottomLines"] = 0
                    vc["isEmbeddedDataTypeEnabled"] = emb_on
            sensors_out.append(item)
    return sensors_out


def collect_serializers(
    selections: list[Selection], store: TemplateStore
) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for sel in selections:
        doc = store.doc(sel.row["template_file"])
        for ser in doc.get("serializers", []):
            merged.setdefault(str(ser.get("name", "")), copy.deepcopy(ser))
    # Ensure every selected module serializer is declared.
    for sel in selections:
        name = sel.row["serializer"]
        if name and name not in merged:
            merged[name] = {
                "name": name,
                "description": f"Maxim {name} Serializer",
                "i2cAddress": sel.row["serializer_i2c"],
                "useCDIv2API": True,
            }
    return list(merged.values())


def collect_deserializers(
    selections: list[Selection], store: TemplateStore
) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for sel in selections:
        doc = store.doc(sel.row["template_file"])
        for des in doc.get("deserializers", []):
            merged.setdefault(str(des.get("name", "")), copy.deepcopy(des))
    return list(merged.values())


def assign_groups(selections: list[Selection]) -> None:
    # Assign a sequential logical-camera group per physical port within each
    # transport side, and derive the VC offset the same way the MAX96712
    # driver does:
    #   - mixed layout (mono + stereo on one deserializer, or >1 stereo):
    #     cumulative pipe offset (stereo = 2 pipes, mono = 1 pipe).
    #   - all-mono layout: VC = physical link index (0/1/2/3).
    #   - single stereo: compacted to VC0/VC1.
    # The driver fixes this layout from the platform config, not the runtime
    # mask, so a subset selection keeps the same VC numbering.
    for is_cd in (True, False):
        side = sorted(
            [s for s in selections if (s.cam < 4) == is_cd],
            key=lambda s: s.cam if s.cam < 4 else s.cam - 4,
        )
        has_mono = any(s.row["type"].upper() == "MONO" for s in side)
        stereo_count = sum(1 for s in side if s.row["type"].upper() == "STEREO")
        is_mixed = (has_mono and stereo_count > 0) or (stereo_count > 1)

        vc_cursor = 0
        for idx, sel in enumerate(side, start=1):
            sel.group = idx
            if is_mixed:
                sel.vc_offset = vc_cursor
                vc_cursor += 2 if sel.row["type"].upper() == "STEREO" else 1
            elif sel.row["type"].upper() == "STEREO":
                sel.vc_offset = 0
            else:
                sel.vc_offset = sel.cam if sel.cam < 4 else sel.cam - 4


def module_config_name(sel: Selection) -> str:
    return f"{sanitize_name(sel.row['preset'])}_CAM{sel.cam}"


def build_module_config(sel: Selection, store: TemplateStore) -> dict[str, Any]:
    row = sel.row
    template_cfg = store.module_config(row)
    cfg = copy.deepcopy(template_cfg)

    template_sensors = cfg.get("sensorInfo", [])
    expected_sensors = 2 if row["type"].upper() == "STEREO" else 1
    if len(template_sensors) != expected_sensors:
        raise ConfigError(
            f"{row['Module Model']}: CSV type {row['type']} expects "
            f"{expected_sensors} sensors, template has {len(template_sensors)}"
        )

    if sel.cam < 4:
        link_index = sel.cam
        transport_index = 1  # CD transport -> CAM0..CAM3
    else:
        link_index = sel.cam - 4
        transport_index = 0  # GH or AB transport -> CAM4..CAM7

    # Sensor id and VC are derived from the cumulative pipe offset computed
    # in assign_groups(). This mirrors the MAX96712 pipe layout (stereo = 2
    # pipes, mono = 1 pipe), so modules on different links never collide:
    # e.g. mono on link0 + stereo on link2 => mono VC0, stereo VC1/2.
    base_vc = sel.vc_offset
    for sensor_idx, sensor in enumerate(template_sensors):
        sensor["name"] = row["sensor_name"]
        sensor["i2cAddress"] = (
            row["sensor_i2c"]
            if sensor_idx == 0
            else (row.get("sensor_i2c_2") or sensor.get("i2cAddress", ""))
        )
        if not sensor["i2cAddress"]:
            raise ConfigError(
                f"{row['Module Model']}: missing I2C address for sensor {sensor_idx}"
            )
        sensor["numContext"] = int(float(row.get("num_context") or 1))
        sensor["id"] = base_vc + sensor_idx
        sensor["deviceIndex"] = sensor_idx
        sensor["sensorGroup"] = sel.group
        if sel.trigger == "external":
            sensor["isTriggerModeEnabled"] = True

        for vc in sensor.get("virtualChannels", []):
            vc["vcIdSrc"] = base_vc + sensor_idx
            vc["vcIdDst"] = base_vc + sensor_idx
            # R39.2.2 queries use Bayer placeholders until CQueryAdapter restores UYVY.
            if row["input_format"].upper() == "YUV":
                vc.update(inputFormat="raw16", cfa="rggb")
            else:
                vc["cfa"] = row["cfa"] or vc.get("cfa", "")
            vc["width"] = int(float(row["width"]))
            vc["height"] = int(float(row["height"]))
            # IMX900 master mode requires the exact template rate (60.023 fps).
            if row["preset"] != "SHW3G_60FPS" or sel.trigger == "external":
                vc["fps"] = float(row["fps"])
            if row["emb_mode"] == "switchable":
                emb_on = sel.emb_decision == EMB_ON
                vc["embeddedTopLines"] = 1 if emb_on else 0
                vc["embeddedBottomLines"] = 0
                vc["isEmbeddedDataTypeEnabled"] = emb_on
            # RAW required modules keep the template EMB fields unchanged.

    cfg["name"] = module_config_name(sel)
    # Preserve the template description instead of appending generated tags.
    if not cfg.get("description"):
        description = row.get("module_description", "").strip()
        if description:
            cfg["description"] = description
    cfg["type"] = cfg.get("type", "GMSL")
    cfg["moduleDriverName"] = row["module_driver"]
    cfg["serInfo"] = {
        "name": row["serializer"],
        "i2cAddress": row["serializer_i2c"],
    }
    cfg["linkMode"] = row["link_mode"]
    cfg["fsyncMode"] = FSYNC_EXTERNAL if sel.trigger == "external" else FSYNC_INTERNAL
    cfg["mipiSettings"] = {
        "dphyRate": int(float(row["dphy_rate"])),
        "phyMode": row["phy_mode"],
    }
    if row.get("eeprom_name"):
        cfg["eepromInfo"] = {
            "name": row["eeprom_name"],
            "i2cAddress": row.get("eeprom_i2c", ""),
        }
    else:
        cfg.pop("eepromInfo", None)

    # Keep transport_index alongside the module config for aggregate building.
    cfg["_generated_transport_index"] = transport_index
    cfg["_generated_link_index"] = link_index
    return cfg


def aggregate_name(mode: str, selections: list[Selection]) -> str:
    # Keep the generated configuration name stable regardless of mode or the
    # selected CAM ports, so callers can always use "-c SGMIXED".
    return "SGMIXED"


def build_document(
    mode: str,
    selections: list[Selection],
    store: TemplateStore,
    fsync_overrides: dict[str, str] | None = None,
) -> tuple[dict[str, Any], str]:
    if not selections:
        raise ConfigError("No camera modules selected")
    selections.sort(key=lambda s: s.cam)
    assign_groups(selections)

    # Validate port rules and VC ranges.
    occupied_ports = {s.cam for s in selections}
    for sel in selections:
        is_stereo = sel.row["type"].upper() == "STEREO"
        if is_stereo:
            if sel.cam % 2 != 0:
                raise ConfigError(
                    f"CAM{sel.cam}: stereo module {sel.row['Module Model']} "
                    "is only allowed on CAM0, CAM2, CAM4, or CAM6"
                )
            blocker = sel.cam + 1
            if blocker in occupied_ports:
                raise ConfigError(
                    f"CAM{sel.cam} has a stereo module; CAM{blocker} must be empty"
                )

    # Build module configs and reuse the template's module-config name when
    # multiple ports share the exact same module definition (e.g. two OX08D
    # on CAM0/CAM2), matching the original single-module JSON layout.
    built: list[tuple[Selection, dict[str, Any], str]] = []
    for sel in selections:
        cfg = build_module_config(sel, store)
        cfg.pop("_generated_transport_index", None)
        cfg.pop("_generated_link_index", None)
        template_name = store.module_config(sel.row).get("name", "")
        canonical = sanitize_name(str(template_name)) if template_name else ""
        if not canonical:
            canonical = module_config_name(sel)
        built.append((sel, cfg, canonical))

    module_cfgs: list[dict[str, Any]] = []
    name_by_sel: dict[int, str] = {}
    sig_to_name: dict[tuple[str, str], str] = {}
    used_names: set[str] = set()
    for sel, cfg, canonical in built:
        sig = json.dumps(
            {k: v for k, v in cfg.items() if k != "name"},
            sort_keys=True,
            ensure_ascii=False,
        )
        key = (canonical, sig)
        if key in sig_to_name:
            chosen = sig_to_name[key]
        elif canonical not in used_names:
            chosen = canonical
        else:
            base = module_config_name(sel)
            chosen = base
            suffix = 2
            while chosen in used_names:
                chosen = f"{base}_{suffix}"
                suffix += 1
        if key not in sig_to_name:
            cfg["name"] = chosen
            sig_to_name[key] = chosen
            used_names.add(chosen)
            module_cfgs.append(cfg)
        else:
            cfg["name"] = sig_to_name[key]
        name_by_sel[id(sel)] = chosen

    refs: list[dict[str, Any]] = []
    for sel in selections:
        transport_index = 1 if sel.cam < 4 else 0
        link_index = sel.cam if sel.cam < 4 else sel.cam - 4
        refs.append(
            {
                "name": name_by_sel[id(sel)],
                "linkIndex": link_index,
                "transportIndex": transport_index,
            }
        )

    first_doc = store.doc(selections[0].row["template_file"])
    platform_blocks = copy.deepcopy(first_doc.get("platformTransportSettings", []))
    if not platform_blocks:
        raise ConfigError("Template has no platformTransportSettings block")
    platform_blocks[0]["enableMasks"] = list(mask_for_ports([sel.cam for sel in selections]))
    template_agg = next(
        (c for c in first_doc.get("cameraConfigs", []) if "cameraModules" in c),
        None,
    )
    if template_agg is not None and template_agg.get("transportSettings"):
        transport_settings = copy.deepcopy(template_agg["transportSettings"])
    else:
        transport_settings = copy.deepcopy(
            platform_blocks[0].get("transportSettings", [])
        )
    if not transport_settings:
        raise ConfigError("Template has no transportSettings")
    if [(t["csiPort"], t["i2cDevice"]) for t in transport_settings] != [(f"csi-{UPPER_PORT.lower()}", UPPER_BUS), ("csi-cd", 9)]:
        raise ConfigError(f"Expected {BOARD} {UPPER_PORT}/CD transport settings")
    aggregate_type = (
        template_agg.get("type", "GMSL")
        if template_agg is not None
        else "GMSL"
    )

    agg_name = aggregate_name(mode, selections)
    descriptions = []
    for sel in sorted(selections, key=lambda s: s.cam):
        row = sel.row
        descriptions.append(
            f"CAM{sel.cam}={row['Module Model']} {row['width']}x{row['height']}"
            f"@{float(row['fps']):g}fps trigger={sel.trigger} emb={sel.emb_decision}"
        )
    if fsync_overrides:
        descriptions.append(
            "FSYNC override: " + ", ".join(
                f"{label}={hz}Hz" for label, hz in sorted(fsync_overrides.items())
            )
        )

    aggregate = {
        "name": agg_name,
        "type": aggregate_type,
        "description": "Generated configuration: " + "; ".join(descriptions),
        "cameraModules": refs,
        "transportSettings": transport_settings,
    }

    doc = {
        "deserializers": collect_deserializers(selections, store),
        "serializers": collect_serializers(selections, store),
        "imageSensors": collect_image_sensors(selections, store),
        "platformTransportSettings": platform_blocks,
        "cameraConfigs": [aggregate] + module_cfgs,
    }

    # Basic internal validation.
    config_names = [c.get("name") for c in doc["cameraConfigs"]]
    if any(not n for n in config_names) or len(config_names) != len(set(config_names)):
        raise ConfigError("Generated configuration contains duplicate or empty names")
    module_names = {c["name"] for c in module_cfgs}
    for ref in refs:
        if ref["name"] not in module_names:
            raise ConfigError(f"Aggregate references missing module config {ref['name']}")
    for cfg in module_cfgs:
        for sensor in cfg.get("sensorInfo", []):
            for vc in sensor.get("virtualChannels", []):
                for key in ("vcIdSrc", "vcIdDst"):
                    if key not in vc:
                        continue
                    value = vc.get(key)
                    if not isinstance(value, int) or not 0 <= value <= 3:
                        raise ConfigError(
                            f"Invalid virtual channel {value} in {cfg['name']}"
                        )
    return doc, agg_name


def mask_for_ports(ports: list[int]) -> tuple[str, str]:
    upper_mask = 0
    cd_mask = 0
    for port in ports:
        if port < 4:
            cd_mask |= 1 << (port * 4)
        else:
            upper_mask |= 1 << ((port - 4) * 4)
    return f"0x{upper_mask:04X}", f"0x{cd_mask:04X}"


def output_mode_flag(selections: list[Selection]) -> str:
    formats = {sel.row["input_format"].strip().upper() for sel in selections}
    if formats <= {"RAW10", "RAW12"}:
        return "-12"
    if formats <= {"YUV", "YUV422", "UYVY"}:
        return "-012R"
    return "--mixed-yuv-output"


def describe_emb_decision(decision: str) -> str:
    if decision == EMB_ON:
        return "on"
    if decision == EMB_OFF:
        return "off"
    if decision == EMB_REQUIRED:
        return "required (template default)"
    return "unsupported (off)"


# MAX96712 MIPI CSI output safe budget. Per-module bandwidth estimates are
# stored in camera_models.csv column bandwidth_gbps.
MAX96712_SAFE_BW_GBPS = 9.0


def estimate_module_bandwidth_gbps(row: dict[str, str]) -> float:
    """Return the module bandwidth estimate stored in camera_models.csv."""
    raw = row.get("bandwidth_gbps", "").strip()
    if not raw:
        raise ConfigError(
            f"Missing bandwidth_gbps in camera_models.csv for module "
            f"{row.get('Module Model', '<unknown>')}"
        )
    try:
        value = float(raw)
    except ValueError as exc:
        raise ConfigError(
            f"Invalid bandwidth_gbps '{raw}' in camera_models.csv for module "
            f"{row.get('Module Model', '<unknown>')}"
        ) from exc
    if value <= 0:
        raise ConfigError(
            f"Non-positive bandwidth_gbps '{raw}' in camera_models.csv for "
            f"module {row.get('Module Model', '<unknown>')}"
        )
    return value


def red_text(text: str, bold: bool = False) -> str:
    if sys.stdout.isatty() and os.environ.get("NO_COLOR") is None:
        code = "\033[1;31m" if bold else "\033[31m"
        return f"{code}{text}\033[0m"
    return text


def module_fsync_requirement_hz(row: dict[str, str]) -> int:
    """Return the internal MAX96712 FSYNC frequency required by a module."""
    model = row.get("Module Model", "")
    driver = row.get("module_driver", "")
    # OMS outputs 30 fps on each VC, but its OX05B/serializer path requires
    # 60 trigger pulses per second per VC from the MAX96712.
    if model == "OMSBDAAN-AB" or driver == "OMSBDAAN_AB":
        return 60
    return 60 if float(row["fps"]) >= 45.0 else 30


def prompt_mixed_controller_fsync(
    selections: list[Selection],
) -> dict[str, str]:
    """Ask for a controller-wide FSYNC rate when a MAX96712 has mixed needs."""
    controllers: dict[str, list[Selection]] = {"CD": [], UPPER_PORT: []}
    for sel in selections:
        if sel.trigger == "external":
            continue
        controllers["CD" if sel.cam < 4 else UPPER_PORT].append(sel)

    overrides: dict[str, str] = {}
    for label in ("CD", UPPER_PORT):
        group = controllers[label]
        if not group:
            continue
        requirements = [
            (sel, module_fsync_requirement_hz(sel.row)) for sel in group
        ]
        unique_hz = {hz for _, hz in requirements}
        if len(unique_hz) <= 1:
            continue

        cam_range = "CAM0-CAM3" if label == "CD" else "CAM4-CAM7"
        print(
            f"\nMixed FSYNC requirements detected on {label} ({cam_range}):"
        )
        for sel, hz in sorted(requirements, key=lambda item: item[0].cam):
            row = sel.row
            detail = (
                "OMS requires 60Hz trigger for 30fps output"
                if module_fsync_requirement_hz(row) == 60 and row.get("Module Model") == "OMSBDAAN-AB"
                else f"{float(row['fps']):g}fps output requires {hz}Hz FSYNC"
            )
            print(
                f"  CAM{sel.cam}: {row['Module Model']} -> {detail}"
            )

        default = "60" if 60 in unique_hz else "30"
        while True:
            answer = ask(
                f"Select controller-wide FSYNC frequency for {label} (30/60)",
                default=default,
            ).strip().lower()
            if answer in ("30", "30fps", "30 hz", "30hz"):
                chosen = "30"
                break
            if answer in ("60", "60fps", "60 hz", "60hz"):
                chosen = "60"
                break
            print("Please enter 30 or 60.")

        overrides[label] = chosen
        print(f"Selected {label} FSYNC frequency: {chosen}Hz")
        has_oms = any(
            sel.row.get("Module Model") == "OMSBDAAN-AB" or
            sel.row.get("module_driver") == "OMSBDAAN_AB"
            for sel in group
        )
        has_60fps = any(
            module_fsync_requirement_hz(sel.row) == 60 and
            sel.row.get("Module Model") != "OMSBDAAN-AB"
            for sel in group
        )
        has_30hz_only = any(
            module_fsync_requirement_hz(sel.row) == 30 for sel in group
        )
        if chosen == "30":
            if has_oms:
                print(red_text(
                    "WARNING: OMS needs 60Hz internal FSYNC for 30fps output; "
                    "with 30Hz FSYNC OMS will drop to about 15fps. Use a "
                    "separate MAX96712 if both OMS and 30Hz modules must run "
                    "at full 30fps."
                ))
            if has_60fps:
                print(red_text(
                    "WARNING: 60fps modules on this controller will not reach "
                    "60fps with a 30Hz FSYNC reference."
                ))
        else:
            if has_30hz_only:
                print(red_text(
                    "WARNING: 30Hz-only modules (for example OX03H) may not "
                    "work correctly with a 60Hz FSYNC reference (OX03H can "
                    "drop to 20fps)."
                ))
    return overrides


def print_bandwidth_estimate(selections: list[Selection]) -> None:
    groups = [
        ("CD (CAM0-CAM3)", [s for s in selections if s.cam < 4]),
        (f"{UPPER_PORT} (CAM4-CAM7)", [s for s in selections if s.cam >= 4]),
    ]
    warnings: list[str] = []
    print("\nEstimated bandwidth per MAX96712 "
          f"(safe limit ~{MAX96712_SAFE_BW_GBPS:.1f} Gbps, "
          "per-module estimates from camera_models.csv):")
    for label, group in groups:
        if not group:
            continue
        total = sum(estimate_module_bandwidth_gbps(sel.row) for sel in group)
        percent = total / MAX96712_SAFE_BW_GBPS * 100.0
        print(f"  {label}: {total:.2f} Gbps / "
              f"{MAX96712_SAFE_BW_GBPS:.2f} Gbps ({percent:.1f}%)")
        if total > MAX96712_SAFE_BW_GBPS:
            warnings.append(
                f"{label}: bandwidth too high, estimated {total:.2f} Gbps "
                f"exceeds the {MAX96712_SAFE_BW_GBPS:.2f} Gbps MAX96712 safe "
                "bandwidth")
    if warnings:
        print(red_text("WARNING: bandwidth risk detected; output may fail or drop frames:",
                       bold=True))
        for warning in warnings:
            print(red_text("  - " + warning))
        print(red_text("  Reduce the number of high-bandwidth modules on the same "
                       f"MAX96712 (CAM0-CAM3 = CD, CAM4-CAM7 = {UPPER_PORT})."))


def run_wizard(
    grouped: dict[str, list[dict[str, str]]],
    trigger_arg: str | None,
    embstatus_arg: str | None,
    output_arg: str | None,
    store: TemplateStore,
) -> Path:
    print("SGX SIPL JSON Configuration Generator")
    print("Select configuration mode:")
    print("  1. Single-type mode (select one module model for all selected ports)")
    print("  2. Mixed mode (select a module model or leave empty for each CAM port)")
    while True:
        mode_answer = ask("Select mode [1/2]", default="1").strip()
        if mode_answer in ("1", "single", "s"):
            mode = "single"
            break
        if mode_answer in ("2", "mixed", "m"):
            mode = "mixed"
            break
        print("Please enter 1 for Single-type mode or 2 for Mixed mode.")

    global_trigger = TRIGGER_VALUES.get(trigger_arg.upper()) if trigger_arg else None
    selections: list[Selection] = []

    print(f"Platform: {BOARD} ({UPPER_PORT}/CD)")
    print_model_catalog(grouped)

    if mode == "single":
        print("\nSingle-type mode: select one module model; all selected ports use the same module.")
        model = select_model(grouped, allow_empty=False, prompt="Select a module model")
        assert model is not None
        row = select_variant(model, grouped[model])
        is_stereo = row["type"].upper() == "STEREO"
        allowed_ports = [0, 2, 4, 6] if is_stereo else list(range(8))
        if is_stereo:
            print("Stereo module: only CAM0, CAM2, CAM4, or CAM6 are allowed;")
            print("the adjacent odd CAM port must stay empty.")
        while True:
            default_ports = ",".join(str(p) for p in allowed_ports)
            raw_ports = ask("Select CAM ports (comma-separated, or 'all')", default=default_ports)
            try:
                ports = parse_port_list(raw_ports, allowed_ports)
                break
            except ValueError as exc:
                print(str(exc))

        emb_decision = decide_emb(row, embstatus_arg)

        for port in ports:
            trigger = global_trigger if global_trigger else prompt_trigger(port)
            selections.append(Selection(port, row, trigger, emb_decision))
    else:
        print("\nMixed mode: assign a module model to each CAM port or press Enter to leave it empty.")
        print("Stereo modules are allowed only on CAM0/CAM2/CAM4/CAM6; the next odd port becomes empty.")
        skip_next = False
        for port in range(8):
            if skip_next:
                print(f"CAM{port}: empty (adjacent to a stereo module on CAM{port - 1})")
                skip_next = False
                continue
            while True:
                model = select_model(
                    grouped,
                    allow_empty=True,
                    prompt=f"CAM{port} module (number/name)",
                )
                if model is None:
                    break
                row = select_variant(model, grouped[model])
                if row["type"].upper() == "STEREO" and port % 2 != 0:
                    print(
                        f"CAM{port}: stereo module '{model}' is only allowed on "
                        "CAM0, CAM2, CAM4, or CAM6. Select another module or leave empty."
                    )
                    continue
                emb_decision = decide_emb(row, embstatus_arg)
                trigger = global_trigger if global_trigger else prompt_trigger(port)
                selections.append(Selection(port, row, trigger, emb_decision))
                if row["type"].upper() == "STEREO":
                    skip_next = True
                break

    if not selections:
        raise ConfigError("No camera modules selected")

    print_bandwidth_estimate(selections)
    fsync_overrides = prompt_mixed_controller_fsync(selections)

    doc, agg_name = build_document(mode, selections, store, fsync_overrides)
    text = json.dumps(doc, indent=4, ensure_ascii=False) + "\n"

    if output_arg:
        out_path = Path(output_arg)
    else:
        default_out = Path("out.json")
        raw_out = ask("Output JSON file", default=str(default_out))
        out_path = Path(raw_out)

    if out_path.exists() and not ask_yes_no(f"Overwrite {out_path}?", default_yes=False):
        raise ConfigError("Output file unchanged")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")

    selected_ports = sorted(sel.cam for sel in selections)
    mask_upper, mask_cd = mask_for_ports(selected_ports)
    mode_flag = output_mode_flag(selections)
    has_emb = any(
        sel.emb_decision in (EMB_ON, EMB_REQUIRED) for sel in selections
    )

    print("\nGenerated JSON:", out_path)
    print("Configuration name (-c):", agg_name)
    print("Selected ports:")
    for sel in sorted(selections, key=lambda s: s.cam):
        row = sel.row
        print(
            f"  CAM{sel.cam}: {row['Module Model']} / {row['preset']} "
            f"{row['width']}x{row['height']}@{float(row['fps']):g}fps, "
            f"driver={row['module_driver']}, ser={row['serializer']}@{row['serializer_i2c']}, "
            f"eeprom={row['eeprom_name'] or 'none'}@{row['eeprom_i2c'] or '-'}, "
            f"sensor_i2c={row['sensor_i2c']}"
            + (f"/{row['sensor_i2c_2']}" if row.get("sensor_i2c_2") else "")
            + f", trigger={sel.trigger}, EMB={describe_emb_decision(sel.emb_decision)}"
        )
    print(f"Mask: -m \"{mask_upper} {mask_cd}\"")
    env_assignments = [
        f"NVSIPL_MAX96712_{label}_FSYNC_HZ={hz}"
        for label, hz in sorted(fsync_overrides.items())
    ]
    if env_assignments and BOARD == "orin":
        env_assignments.append("NVSIPL_SG8A_ORIN=1")
    if env_assignments:
        print("FSYNC overrides:", ", ".join(env_assignments))
        prefix = "sudo env " + " ".join(env_assignments) + " "
    else:
        prefix = "sudo "
    command = (
        f"{prefix}nvsipl_camera -t {shlex.quote(str(out_path))} -c {agg_name} "
        f"-m \"{mask_upper} {mask_cd}\" --enable-camera-hal -s -Z {mode_flag}"
    )
    print("Run examples:")
    print("  # 1. Show detailed EMB/metadata (-M):")
    print("  " + command + " -M")
    print("  # 2. Do not show detailed EMB/metadata:")
    print("  " + command)
    print("  # 3. Enable display preview (--egl-display):")
    print("  " + command + " --egl-display")
    return out_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="SGX-SIPL-JSON-SET.py",
        description=(
            "Generate an nvsipl_camera JSON configuration interactively from "
            "camera_models.csv. The wizard supports Single-type mode and Mixed "
            "mode, per-port trigger selection, EMB on/off selection, frame-rate "
            "variant selection, and stereo port constraints."
        ),
        epilog=(
            "Rules:\n"
            "  MONO modules may be placed on any CAM port from CAM0 to CAM7.\n"
            "  STEREO modules may be placed only on CAM0, CAM2, CAM4, or CAM6;\n"
            "  the adjacent odd port (CAM1, CAM3, CAM5, or CAM7) must stay empty.\n"
            "  RAW modules keep required EMB.\n"
            "  YUV modules based on ISX031, ISX028C, or GW5 can toggle EMB.\n"
            "  Other YUV modules do not support EMB and stay disabled.\n\n"
            "Examples:\n"
            "  python3 SGX-SIPL-JSON-SET.py --trigger E --embstatus en -o out.json\n"
            "  python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o out.json\n"
            "  python3 SGX-SIPL-JSON-SET.py"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--trigger",
        type=str.upper,
        choices=("I", "E"),
        metavar="{I,E}",
        help=(
            "Set every selected port to internal trigger (I) or external trigger (E). "
            "If this option is omitted, the script asks for the trigger mode of each port."
        ),
    )
    parser.add_argument(
        "--embstatus",
        type=str.lower,
        choices=("en", "dis"),
        metavar="{en,dis}",
        help=(
            "en: turn EMB on for all modules that support EMB; "
            "dis: turn EMB off for all modules that support disabling EMB. "
            "If omitted, the script asks for switchable modules."
        ),
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="PATH",
        help="Write the generated JSON to PATH. If omitted, the script prompts for a path.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        _, grouped = load_catalog()
        store = TemplateStore(QUERY_DIR)
        run_wizard(grouped, args.trigger, args.embstatus, args.output, store)
        return 0
    except ConfigError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
