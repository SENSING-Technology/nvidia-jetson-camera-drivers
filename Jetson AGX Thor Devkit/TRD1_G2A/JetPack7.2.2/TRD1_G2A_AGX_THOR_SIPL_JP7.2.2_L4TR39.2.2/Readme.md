#### Jetpack version

* Jetpack 7.2.2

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

* SHF2G/SHW2G (Monocular, RAW10, 1920x1200)
  * estimated bandwidth at 30 fps: 0.83 Gbps per module
  * estimated bandwidth at 60 fps: 1.66 Gbps per module
  * max per MAX96712：4 (max 8 cameras total with two MAX96712)

* SHW3G (Monocular, RAW)

   * SHW3G (30fps, RAW12)
      * estimated bandwidth: ~1.4 Gbps (4 lanes, ~0.3 Gbps/lane)
      * max per MAX96712: 4 (max 8 cameras total with two MAX96712)

   * SHW3G (60fps, RAW10)
      * estimated bandwidth: ~2.3 Gbps (4 lanes, ~0.6 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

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
   * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

* SDT2BC01 (Stereo, UYVY)
   * estimated bandwidth: ~5.0 Gbps (4 lanes, ~1.2 Gbps/lane)
   * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

* S36/S36A (Stereo, YUV)

   * S36/S36A (1920x1536 @ 30fps)
      * estimated bandwidth: ~3.4 Gbps (4 lanes, ~0.9 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * S36/S36A (1920x1080 @ 30fps)
      * estimated bandwidth: ~2.4 Gbps (4 lanes, ~0.6 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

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

   * SHF3H (60 fps)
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
      * max per MAX96712: 3 (max 6 cameras total with two MAX96712)

   * OMSBDAAN-AA
      * estimated bandwidth: ~2.9 Gbps (4 lanes, ~0.7 Gbps/lane)
      * max per MAX96712: 3 (max 6 cameras total with two MAX96712)

   * SG8S-AR0820C-5300-G2A-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * SG8-OX08DC-5300-G2G-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

   * SG8-ISX028C-G2G-Hxxx
      * estimated bandwidth: ~4.8 Gbps (4 lanes, ~1.2 Gbps/lane)
      * max per MAX96712: 2 (max 4 cameras total with two MAX96712)

#### Quick Bring Up

1. Flashing

    NVIDIA's default pinmux configuration does not enable GPIO functionality for CAM0_PWDN and CAM1_PWDN. Update the pinmux configuration and reflash the device.

    Copy and replace the files in source/Linux_for_Tegra/bootloader/ from the driver package to $work_path/Linux_for_Tegra/bootloader/


    For external triggering, verify that PK.05 uses rsvd1, pull-down and tristate after flashing.

2. Connect the Camera to the ports on the adapter board.

   ![Camera](pictures/camera_connection.jpg)

   CN2 (CAM0/CAM1/CAM2/CAM3)

   CN1 (CAM4/CAM5/CAM6/CAM7)

   Note: Stereo camera needs an even port (CAM0/2/4/6) and the next port must be free.


3. Copy the driver package to the working directory of the Jetson device, such as “/home/nvidia”

   ```
   /home/nvidia/TRD1_G2A_AGX_THOR_SIPL_JP7.2.2_L4TR39.2.2
   ```

4. Enter the driver directory, run the script "install.sh"

   ```
   cd TRD1_G2A_AGX_THOR_SIPL_JP7.2.2_L4TR39.2.2
   chmod a+x ./install.sh
   ./install.sh
   ```

5. Bring up the camera

   After reboot, return to the driver directory and set the performance mode.

   ```bash
   sudo nvpmodel -m 0
   sudo jetson_clocks
   ```

   **5.1 Generate the camera configuration**

   Use a preset from the [camera guides](docs/) or run the [JSON wizard](docs/sgx_sipl_json_set.md).

   ```bash
   python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o out.json
   ```

   * Choose `1` for one model or `2` for mixed cameras. In mixed mode, press Enter to skip unused ports.
   * Connect stereo modules to CAM0, CAM2, CAM4 or CAM6 and leave the next odd port empty.
   * Use `--trigger E` for external sync (section 6). Use `--embstatus en` only with compatible firmware. Required EMB stays enabled.

   **5.2 Start capture**

   Check the bandwidth estimate and run the command printed by the wizard, including any FSYNC settings. The first mask selects CAM4–7 (AB) and the second selects CAM0–3 (CD). Append `--egl-display` for preview.

   For example, select S56C on CAM0 and M3A on CAM2 and CAM3. Leave the other ports empty.

   ```bash
   sudo nvsipl_camera -t out.json -c SGMIXED \
     -m "0x0000 0x1101" \
     --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
   ```

6. Camera Trigger Sync

   Note: The SHW3G module does not support the deserializer's internal trigger. When configured to osc_manual, the sensor operates in Master mode.

   6.1 External Trigger Mode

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