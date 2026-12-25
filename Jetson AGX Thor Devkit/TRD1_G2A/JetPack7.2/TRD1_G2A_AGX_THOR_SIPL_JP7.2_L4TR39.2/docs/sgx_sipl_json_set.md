# SGX-SIPL-JSON-SET.py User Guide

## 1. Script Location and Purpose

The script is located in the root directory of the driver package:

```text
SGX-SIPL-JSON-SET.py
```

It interactively generates a JSON configuration that can be used directly by `nvsipl_camera`, based on `camera_models.csv` and the existing templates under `query/trd1_g2a/`.

Run it from the root directory of the driver package:

```bash

python3 SGX-SIPL-JSON-SET.py --help
```

## 2. Port and EMB Usage Rules

- Monocular modules can be connected to any port from CAM0 to CAM7.
- Stereo modules **can only be connected to CAM0, CAM2, CAM4, or CAM6**. The next adjacent odd port must remain empty:
  - When CAM0 has a stereo module, CAM1 must be empty.
  - When CAM2 has a stereo module, CAM3 must be empty.
  - When CAM4 has a stereo module, CAM5 must be empty.
  - When CAM6 has a stereo module, CAM7 must be empty.
- `--trigger I`: all selected ports use internal trigger; `--trigger E`: all selected ports use external trigger.
- `--embstatus en`: turn EMB on for all modules that support toggling EMB.
- `--embstatus dis`: turn EMB off for all modules that support toggling EMB.
- EMB is required by the template for RAW modules (such as S56C, SHW5G, and SG8-OX08DC-G2G). These modules are not turned off by `--embstatus dis` and keep their template default of EMB on.
- Among YUV modules, only models that support toggling EMB respond to `--embstatus en/dis`; unsupported modules remain off.

### 2.1 Common Generation Commands

1. To generate a configuration with internal trigger and EMB enabled, use:

   ```bash
   python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus en -o <output-file>.json
   ```

2. To generate a configuration with external trigger and EMB disabled, use:

   ```bash
   python3 SGX-SIPL-JSON-SET.py --trigger E --embstatus dis -o <output-file>.json
   ```

## 3. Command-Line Options

```bash
python3 SGX-SIPL-JSON-SET.py [options]
```

| Option | Description |
| --- | --- |
| `--trigger I` | Use internal trigger for all selected ports |
| `--trigger E` | Use external trigger for all selected ports |
| `--embstatus en` | Turn EMB on for all modules that support toggling EMB |
| `--embstatus dis` | Turn EMB off for all modules that support toggling EMB |
| `-o PATH` / `--output PATH` | Specify the output JSON file path |
| `--help` | Show help information |

If `--trigger` is omitted, the script asks for internal or external trigger for each selected port. If `--embstatus` is omitted, the script asks whether to turn EMB on for each module that supports toggling EMB. If the output path already exists, the script asks whether to overwrite it.

## 4. Interactive Workflow

After starting the script, follow the prompts in order:

1. Select the configuration mode:
   - `1`: Single-type mode; the same module model is used on all selected ports.
   - `2`: Mixed mode; specify a module model for each CAM port so different modules can be mixed.
2. Single-type mode:
   - Enter the menu number for the module model.
   - If the model has multiple resolution/frame-rate variants, select the variant number.
   - Enter a port list (for example, `0,1`) or `all`.
3. Mixed mode:
   - Enter the menu number for the module model in order from CAM0 to CAM7; press Enter directly to leave that port empty.
   - If a stereo module is assigned to a port, the script automatically leaves the next adjacent odd port empty.
   - If the module has multiple variants, select the variant number.
4. Specify the output file path (prompted only if `-o` is not provided).
5. After all ports are selected, the script reads `bandwidth_gbps` for each module from `camera_models.csv` and totals the estimated bandwidth for CD (CAM0-CAM3) and AB (CAM4-CAM7). A bandwidth-too-high `WARNING` is printed only when the total exceeds the 9 Gbps safe bandwidth of a single MAX96712; no warning is printed below 9 Gbps.
6. If modules on the same MAX96712 (CD or AB) have different internal FSYNC requirements (a mix of 30 Hz and 60 Hz), the script prompts for a choice:
   - Select `30` or `60` as the controller-wide FSYNC frequency shared by all links on that controller.
   - Although OMS outputs 30 fps, it requires 60 Hz trigger pulses internally, so it is treated as a 60 Hz requirement.
   - If all modules on the same controller have the same requirement, no prompt is shown.
   - After selection, possible compatibility warnings are printed, and `NVSIPL_MAX96712_<CD/AB>_FSYNC_HZ=<30/60>` is added to the generated run command so the driver overrides automatic selection with the chosen option.
7. After generating the JSON, the script prints:
   - The generated JSON path
   - `Configuration name (-c)`
   - The module, resolution, frame rate, trigger mode, and EMB status for each selected CAM port
   - `Mask`
   - Run environment variables for the mixed FSYNC selection, if any
   - Three `nvsipl_camera` run examples

## 5. Run Examples After Generation

The script prints three examples at the end:

1. Show detailed EMB/metadata: with `-M`
2. Do not show detailed EMB/metadata: without `-M`
3. Enable EGL display preview: with `--egl-display`

After generation, copy and run the commands printed by the script directly. Do not modify the configuration name, port mask, or output mode parameters.

---

## 6. Example 1

### 6.1 Connections and Requirements

| Port | Menu Number | Module | Selection/Configuration | Trigger | EMB |
| --- | --- | --- | --- | --- | --- |
| CAM0 | 2 | S56C | 2560x1984@30fps, stereo | Internal | required (kept on) |
| CAM1 | - | Empty | CAM0 is stereo, so the adjacent port must be empty | - | - |
| CAM2 | 16 | SHF3L | 1920x1536@30fps, monocular YUV | Internal | On |
| CAM3 | 16 | SHF3L | 1920x1536@30fps, monocular YUV | Internal | On |
| CAM4 | 4 | S36 | Variant 1: 1920x1536@30fps, stereo | Internal | On |
| CAM5 | - | Empty | CAM4 is stereo, so the adjacent port must be empty | - | - |
| CAM6 | 9 | SHW5G | 2560x1984@30fps, monocular RAW10 | Internal | required (kept on) |
| CAM7 | 9 | SHW5G | 2560x1984@30fps, monocular RAW10 | Internal | required (kept on) |

Note: The stereo modules S56C and S36 are connected to CAM0 and CAM4, respectively, which follows the rule that stereo modules can only be connected to CAM0, CAM2, CAM4, or CAM6. CAM1 and CAM5 remain empty.

### 6.2 Generation Command

```bash

python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus en -o out.json
```

### 6.3 Interactive Input Order

```text
Select mode [1/2]: 2          # Mixed mode
CAM0 module: 2                # 2 = S56C
CAM1: automatically left empty (CAM0 is stereo)
CAM2 module: 16               # 16 = SHF3L
CAM3 module: 16               # 16 = SHF3L
CAM4 module: 4                # 4 = S36
Select variant number [1]: 1  # 1 = S36_1920X1536_30FPS
CAM5: automatically left empty (CAM4 is stereo)
CAM6 module: 9                # 9 = SHW5G
CAM7 module: 9                # 9 = SHW5G
```

Enter only the menu numbers during interaction. Text after `#` is a comment and is not required.

### 6.4 Generated Result

- JSON file: `out.json`
- Configuration name: `SGMIXED`
- Mask: `"0x1101 0x1101"`

Run examples:

```bash
# 1. Show detailed EMB/metadata
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1101 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output -M

# 2. Do not show detailed EMB/metadata
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1101 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output

# 3. Enable EGL preview
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1101 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
```

---

## 7. Example 2

### 7.1 Connections and Requirements

| Port | Menu Number | Module | Selection/Configuration | Trigger | EMB |
| --- | --- | --- | --- | --- | --- |
| CAM0 | 12 | SG8-OX08DC-G2G | 3840x2160@30fps, monocular RAW12 | Internal | required (kept on) |
| CAM1 | 16 | SHF3L | 1920x1536@30fps, monocular YUV | Internal | Off |
| CAM2 | - | Empty | Left empty | - | - |
| CAM3 | - | Empty | Left empty | - | - |
| CAM4 | 9 | SHW5G | 2560x1984@30fps, monocular RAW10 | Internal | required (kept on) |
| CAM5 | 9 | SHW5G | 2560x1984@30fps, monocular RAW10 | Internal | required (kept on) |
| CAM6 | 9 | SHW5G | 2560x1984@30fps, monocular RAW10 | Internal | required (kept on) |
| CAM7 | 20 | SG3-ISX031C-GMSL2F-Hxxx | 1920x1536@30fps, monocular YUV | Internal | Off |

Note: All modules in this example are monocular, so stereo port restrictions do not apply. `--embstatus dis` turns EMB off for the switchable SHF3L and SG3-ISX031C-GMSL2F-Hxxx modules. EMB is required for the RAW modules SG8-OX08DC-G2G and SHW5G and remains on.

### 7.2 Generation Command

```bash

python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o out.json
```

### 7.3 Interactive Input Order

```text
Select mode [1/2]: 2          # Mixed mode
CAM0 module: 12               # 12 = SG8-OX08DC-G2G
CAM1 module: 16               # 16 = SHF3L
CAM2 module: (press Enter to leave empty)
CAM3 module: (press Enter to leave empty)
CAM4 module: 9                # 9 = SHW5G
CAM5 module: 9                # 9 = SHW5G
CAM6 module: 9                # 9 = SHW5G
CAM7 module: 20               # 20 = SG3-ISX031C-GMSL2F-Hxxx
```

Enter only the menu numbers during interaction. Text after `#` is a comment and is not required. Use the menu numbers printed in the `Available camera modules` list at startup.

### 7.4 Generated Result

- JSON file: `out.json`
- Configuration name: `SGMIXED`
- Mask: `"0x1111 0x0011"`

Run examples:

```bash
# 1. Show detailed EMB/metadata
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1111 0x0011" --enable-camera-hal -s -Z --mixed-yuv-output -M

# 2. Do not show detailed EMB/metadata
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1111 0x0011" --enable-camera-hal -s -Z --mixed-yuv-output

# 3. Enable EGL preview
sudo nvsipl_camera -t out.json -c SGMIXED -m "0x1111 0x0011" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
```
