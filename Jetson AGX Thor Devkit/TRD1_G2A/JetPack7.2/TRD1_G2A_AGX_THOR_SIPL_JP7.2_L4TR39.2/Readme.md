#### Jetpack version

* Jetpack 7.2

#### Supported Camera Modules

Bandwidth Estimate Notes:

* Estimated module bandwidth = sum over all sensors of `width x height x fps x bpp x 1.2` (20% protocol/blanking overhead, 4 MIPI lanes). The per-module estimate is stored in the `bandwidth_gbps` column of `camera_models.csv`.
* One MAX96712 safe MIPI CSI-2 output bandwidth is about **9.0 Gbps**. Max per MAX96712 also respects physical port limits: up to 4 mono modules, or up to 2 stereo modules (only CAM0/2/4/6, adjacent odd port must be free).
* The 8-port platform uses two MAX96712 devices: **CD (CAM0-CAM3)** and **AB (CAM4-CAM7)**. Total system max = 2 x per-MAX96712 max.
* Example: `SG8-ISX028C-G2G-Hxxx` (3840x2160@30 YUV422) is about **4.8 Gbps** (4 lanes x about 1.2 Gbps/lane). Two such modules on one MAX96712 need about **9.6 Gbps > 9.0 Gbps**, so only **1 per MAX96712** (2 in total) is allowed.
* `SGX-SIPL-JSON-SET.py` reads `bandwidth_gbps` from `camera_models.csv`, sums the selected modules for each MAX96712 right after port selection, and prints a `WARNING` when the total exceeds 9.0 Gbps (or reaches 80%, about 7.2 Gbps, of the safe limit).

* SG8-OX08DC-G2G-Hxxx (Monocular, RAW)
  * estimated bandwidth: ~3.6 Gbps (4 lanes, ~0.9 Gbps/lane)
  * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

* SG3-OX03H10C-G2F-Hxxx (Monocular, RAW)
  * estimated bandwidth: ~1.3 Gbps (4 lanes, ~0.3 Gbps/lane)
  * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

* SHW3G (Monocular, RAW)

   * SHW3G (30fps, RAW12)
      * estimated bandwidth: ~1.4 Gbps (4 lanes, ~0.3 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SHW3G (60fps, RAW10)
      * estimated bandwidth: ~2.3 Gbps (4 lanes, ~0.6 Gbps/lane)
      * max per MAX96712: 3 (max 6 cameras total with two MAX96712)

* SHW5G (Monocular, RAW)
  * estimated bandwidth: ~1.8 Gbps (4 lanes, ~0.5 Gbps/lane)
  * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

* SHF5G (Monocular, RAW)
  * estimated bandwidth: ~1.8 Gbps (4 lanes, ~0.5 Gbps/lane)
  * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

* OMSBDAAN-AB (YUV RGB/IR, 2 sensors)
  * estimated bandwidth: ~5.4 Gbps (4 lanes, ~1.3 Gbps/lane)
  * max per MAX96712: 1 (max 2 cameras total with two MAX96712)

* Astra S56C/S56/S56D (Stereo, RAW)
  * estimated bandwidth: ~3.7 Gbps (4 lanes, ~0.9 Gbps/lane)
  * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

* S56Y (Stereo, UYVY)
   * estimated bandwidth: ~5.0 Gbps (4 lanes, ~1.2 Gbps/lane)
   * max per MAX96712: 1 (max 2 cameras total with two MAX96712)

* SDT2BC01 (Stereo, UYVY)
   * estimated bandwidth: ~5.0 Gbps (4 lanes, ~1.2 Gbps/lane)
   * max per MAX96712: 1 (max 2 cameras total with two MAX96712)

* S36/S36A(Stereo, YUV)

   * S36-ISX031-G2G (1920x1536 @ 30fps)
      * estimated bandwidth: ~3.4 Gbps (4 lanes, ~0.9 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * S36-ISX031-G2G (1920x1080 @ 30fps)
      * estimated bandwidth: ~2.4 Gbps (4 lanes, ~0.6 Gbps/lane)
      * max per MAX96712: 2 (stereo port limit; max 4 cameras total with two MAX96712)

* SGX-YUV-GMSL2 (Monocular, YUV)

   * SG2-IMX390C-5200-G2A-Hxxx
      * estimated bandwidth: ~1.2 Gbps (4 lanes, ~0.3 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SG2-AR0233-5200-G2A-Hxxx
      * estimated bandwidth: ~1.2 Gbps (4 lanes, ~0.3 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SHF2GY/SYW2G/SYF2G
      * estimated bandwidth: ~1.3 Gbps (4 lanes, ~0.3 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SHF3L
      * estimated bandwidth: ~1.7 Gbps (4 lanes, ~0.4 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * M3A
      * estimated bandwidth: ~1.7 Gbps (4 lanes, ~0.4 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SHF3H
      * estimated bandwidth: ~3.4 Gbps (4 lanes, ~0.9 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * SG3-ISX031C-GMSL2-Hxxx
      * estimated bandwidth: ~1.7 Gbps (4 lanes, ~0.4 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SG3-ISX031C-GMSL2F-Hxxx
      * estimated bandwidth: ~1.7 Gbps (4 lanes, ~0.4 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SG3S11AFxK
      * estimated bandwidth: ~1.7 Gbps (4 lanes, ~0.4 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SG5-IMX490C-5300-GMSL2-Hxxx
      * estimated bandwidth: ~3.1 Gbps (4 lanes, ~0.8 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * OMSBDAAN-AA
      * estimated bandwidth: ~2.9 Gbps (4 lanes, ~0.7 Gbps/lane)
      * max per MAX96712: 3 (max 6 cameras total with two MAX96712)

   * SG8S-AR0820C-5300-G2A-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 1 (max 2 cameras total with two MAX96712)

   * SG8-OX08DC-5300-G2G-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 1 (max 2 cameras total with two MAX96712)

   * SG8-ISX028C-G2G-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 1 (max 2 cameras total with two MAX96712)



#### Quick Bring Up

1. Flashing

    Since NVIDIA's official pinmux definitions do not enable the I2C functionality for I2C9, nor do they enable GPIO functionality for CAM0_PWDN and CAM1_PWDN, it is necessary to modify the pinmux definitions and re-flash the device.

    Copy and replace the files in source/Linux_for_Tegra/bootloader/ from the driver package to $work_path/Linux_for_Tegra/bootloader/


2. Connect the Camera to the ports on the adapter board.

   ![Camera](pictures/camera_connection.jpg)

   CN2 (CAM0/CAM1/CAM2/CAM3)

   CN1 (CAM4/CAM5/CAM6/CAM7)

   Note: Stereo camera needs an even port (CAM0/2/4/6) and the next port must be free.


3. Copy the driver package to the working directory of the Jetson device, such as “/home/nvidia”

   ```
   /home/nvidia/TRD1_G2A_AGX_THOR_SIPL_JP7.2_L4TR39.2
   ```

4. Enter the driver directory, run the script "install.sh""

   ```
   cd TRD1_G2A_AGX_THOR_SIPL_JP7.2_L4TR39.2
   chmod a+x ./install.sh
   ./install.sh
   ```

5. Bring up the camera

   After the device reboots, switch the Jetson device to maximum performance mode
   ```
   sudo nvpmodel -m 0
   sudo jetson_clocks
   ```

   To mix multiple module types, generate a JSON file with the `SGX-SIPL-JSON-SET.py` script according to your use case. For a single module type, you can refer directly to the documents under the `docs` directory; the script also supports generating a JSON file for a single module type.

   5.1 SGX-SIPL-JSON-SET.py Script Usage

   The `SGX-SIPL-JSON-SET.py` script interactively generates the `nvsipl_camera` JSON configuration.
   It supports Single-type mode (all ports use the same model) and Mixed mode (each port selects a model individually).

   **Usage Examples (copy and run directly)**

   **Example 1: Internal trigger, EMB disabled, output to `out.json`**

   ```
   python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o out.json
   ```

   **Example 2: Internal trigger, EMB enabled, output to `out.json`**

   ```
   python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus en -o out.json
   ```

   > Note: For YUV output with EMB, make sure the module firmware can output EMB; otherwise the camera may fail to light up.

   **Example 3: External trigger, EMB disabled, output to `out.json`**

   ```
   python3 SGX-SIPL-JSON-SET.py --trigger E --embstatus dis -o out.json
   ```

   **Command-line Arguments**

   | Argument | Description |
   | --- | --- |
   | `--trigger I|E` | Set all ports to internal trigger (I) or external trigger (E). If omitted, the script asks for each port. |
   | `--embstatus en|dis` | Enable (en) or disable (dis) EMB for all switchable modules. If omitted, the script asks for each switchable module. |
   | `-o, --output PATH` | Output JSON file path. Defaults to `out.json` if omitted. |

   **Interactive Walkthrough**

   **Step 1: Choose the configuration mode**

   ```
   Select mode [1/2]:
   ```

   | Option | Meaning | How to choose |
   | --- | --- | --- |
   | `1` Single-type mode | All selected ports use the same module model | Choose 1 when all cameras are the same model |
   | `2` Mixed mode | Each CAM port selects its own model, or can be left empty | Choose 2 when mixing different modules (RAW+YUV, stereo+mono, etc.) |

   **Step 2: Select the module model**

   The script first prints the list of available modules, for example:

   ```
   Available camera modules:
     1. S36     1920x1536 @ 30 fps, YUV, STEREO, EMB=switchable, preset=S36_...
     2. S56C    2560x1984 @ 30 fps, RAW10, STEREO, EMB=required, preset=S56C
     3. SHF2GY  1920x1200 @ 30 fps, YUV, MONO, EMB=switchable, preset=SGX_YUV_...
   ```

   - Single-type mode: at the `Select a module model:` prompt, enter the number or the exact model name.
   - Mixed mode: at the per-port `CAM0 module (number/name):`, `CAM1 module ...`, ... prompts, enter the number or the model name;
     press **Enter to leave the port empty** if no camera is connected there (you can also enter `0`, `-`, `none`, or `empty`).
   - If a model has multiple resolution/frame-rate variants (for example, S36 has 1920x1536@30 and 1920x1080@30),
     the script then prompts `Select variant number:`; enter the number to choose.

   **Step 3: Select CAM ports (single-type mode only)**

   ```
   Select CAM ports (comma-separated, or 'all'):
   ```

   - MONO modules: any CAM0-CAM7 port, for example enter `0,2,3` or `all`.
   - STEREO modules: only CAM0 / CAM2 / CAM4 / CAM6; the adjacent odd port is left empty automatically. Invalid ports are rejected and re-prompted.
   - Mixed mode skips this step (ports are already assigned per-port in Step 2).

   **Step 4: Choose the trigger mode**

   ```
   CAM0 trigger [I=internal, E=external]:
   ```

   | Option | Meaning | How to choose |
   | --- | --- | --- |
   | `I` internal | The deserializer generates the sync signal; all cameras on the same MAX96712 stay synchronized, no external signal needed | Choose I for normal use |
   | `E` external | Uses an external trigger signal; an external source is required (see section 6, Camera Trigger Sync) | Choose E when external hardware sync is required |

   **Step 5: Choose EMB (embedded data)**

   The script handles EMB automatically based on the module's capability; it does not always ask:

   - `required`: RAW modules must have EMB enabled; the script keeps it on and does not ask.
   - `unsupported`: modules without EMB support; the script keeps it off and does not ask.
   - `switchable`: prompts `Enable EMB for this module? [Y=on, N=off]:`

   | Option | Meaning | How to choose |
   | --- | --- | --- |
   | `Y` Enable EMB | Adds the embedded-data lines (exposure/gain etc.) to the frame; viewable with `-M` | Enable when you need the metadata |
   | `N` Disable EMB | No embedded-data lines in the frame | Disable for most YUV modules or when metadata is not needed |

   If `--embstatus en` / `--embstatus dis` is passed on the command line, this prompt is skipped and EMB is turned on/off globally.

   **Step 6: FSYNC frequency (only in mixed configurations)**

   When modules on the same MAX96712 require different FSYNC frequencies (for example, a 30 fps module plus a 60 fps module, or OMSBDAAN which requires 60 Hz), the script prompts:

   ```
   Select controller-wide FSYNC frequency for CD (30/60):
   ```

   | Option | Meaning | How to choose |
   | --- | --- | --- |
   | `30` | 30 Hz sync | Follow the script's printed guidance and default value |
   | `60` | 60 Hz sync | Generally choose 60 when a 60 fps module or OMSBDAAN is present |

   **Step 7: Output file**

   ```
   Output JSON file:   (default out.json)
   ```

   Press Enter to use the default `out.json`, or enter a custom path.

   **Generated Result and Run Command**

   After generation, the script prints:

   - The configuration name (always `SGMIXED`)
   - A summary of each port's module / trigger / EMB
   - The mask: `-m "0xAB 0xCD"`
   - A ready-to-copy run command

   Copy the printed run command directly, for example:

   ```
   sudo nvsipl_camera -t out.json -c SGMIXED \
     -m "0x0000 0x1101" \
     --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
   ```

   The `<mode-flag>` is determined automatically from the module combination: `-12` for all-RAW, `-012R` for all-YUV, and `--mixed-yuv-output` for a RAW/YUV mix.

   **Notes**

   - STEREO modules can only be connected to even ports CAM0/2/4/6; the adjacent odd port is left empty automatically.
   - The safe bandwidth limit per MAX96712 is about 9.0 Gbps; the script prints a WARNING when it is exceeded. Spread high-bandwidth modules across the two MAX96712 devices (CAM0-CAM3 = CD, CAM4-CAM7 = AB).
   - When mixing modules with different FSYNC requirements, follow the prompt to unify the FSYNC frequency.

   For more detailed instructions, refer to `docs/sgx_sipl_json_set.md`.

6. Camera Trigger Sync

   6.1 Set the camera fsync Mode

   Update the corresponding JSON configuration file located in the query/trd1_g2a directory.

   ```
   "fsyncMode": "external"
   ```

   fsyncMode field description:
   ```
   osc_manual: The deserializer generates the synchronization trigger for all cameras connected to the same deserializer. An external trigger signal is not required.
   external: All cameras are synchronized using an external trigger signal.
   ```
   Note: The SHW3G module does not support the deserializer's internal trigger. When configured to osc_manual, the sensor operates in Master mode.

   6.2 External Trigger Mode

   When fsyncMode is configured as external, an external trigger signal is required.


   External Trigger Port: CN4

   The PIN1(CAM-FSYNC1) and PIN6 correspond to the external trigger signal pin and ground pin respectively. Connect the corresponding pins of the signal generator to these pins.

   ```
   PIN1(CAM-FSYNC1) Trigger Signal Parameters:
   Frequency: 30 Hz
   Amplitude: 3.3V
   Bias: 1.6V
   Duty Cycle: 10%

   PIN 6: GND
   ```

   For the SWH3G(30fps) module, an additional 81kHz PWM signal is required on PIN4 (CAM-FSYNC4, for CAM0 to CAM3) and PIN2 (CAM-FSYNC2, for CAM4 to CAM7).

   ```
   CAM-FSYNC4 pin and CAM-FSYNC2 Pin Trigger Signal Parameters:
   Frequency: 81kHz
   Amplitude: 3.3V
   Bias: 1.6V
   Duty Cycle: 90%
   
   PIN 6: GND
   ```

   For the SWH3G(60fps) module, an additional 148.74kHz PWM signal is required on PIN4 (CAM-FSYNC4, for CAM0 to CAM3) and PIN2 (CAM-FSYNC2, for CAM4 to CAM7).

   ```
   CAM-FSYNC4 pin and CAM-FSYNC2 Pin Trigger Signal Parameters:
   Frequency: 148.74kHz
   Amplitude: 3.3V
   Bias: 1.6V
   Duty Cycle: 80%
   
   PIN 6: GND
   ```


