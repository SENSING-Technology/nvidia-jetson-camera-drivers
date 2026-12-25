## How to bring up SG3-ISX031C-GMSL2 Camera Modules

 1. Supported Camera Specifications

   | Camera Model | GMSL Rate | Resolution |
   | :--- | :---: | :---: |
   | `SG3-ISX031C-GMSL2-Hxxx` | 6G | 1920x1536 |
   | `SG3-ISX031C-GMSL2F-Hxxx` | 3G | 1920x1536 |
   | `SG3S11AFxK` | 3G | 1920x1536 |
   | `SHF3L` | 6G | 1920x1536 |
   | `SHF3H` | 6G | 1920x1536 |

   * Output format: UYVY (YUV422). SHF3H supports 1920x1536 @ 60fps; other ISX031 models support 1920x1536 @ 30fps.
   * Maximum 8 monocular modules.


 2. Update the JSON configuration file

   Install the driver package first.

   ```
   cd /home/nvidia/guo/TRD1_G2A_AGX_THOR_SIPL_JP7.2_L4TR39.2
   sudo ./install.sh
   sudo nvpmodel -m 0
   sudo jetson_clocks
   ```

   **Target file:** `query/trd1_g2a/sgx_isx031_gmsl2.json`

   **Parameter Mapping:**
   * `SGX_ISX031_8CH`: 8 monocular modules, CSI-CD link0~3 (CAM0~CAM3) + CSI-AB link0~3 (CAM4~CAM7), 6G link
   * `SGX_ISX031_1920X1536_30FPS`: single module definition (1920x1536 @ 30fps), 6G link
   * `SGX_ISX031_8CH_60FPS`: same 8-module layout for SHF3H 1920x1536 @ 60fps, 6G link
   * `SGX_ISX031_1920X1536_60FPS`: SHF3H single module definition (1920x1536 @ 60fps), 6G link
   * `SGX_ISX031_8CH_3G`: same 8-module layout for 3G modules
   * `SGX_ISX031_1920X1536_30FPS_3G`: single module definition (1920x1536 @ 30fps), 3G link

   Use the `_3G` configurations for `SG3-ISX031C-GMSL2F-Hxxx` and
   `SG3S11AFxK`; use the default configurations for the 6G models.

   Example configuration structure:

   ```
   "cameraConfigs": [
       {
           "name": "SGX_ISX031_8CH",
           ...
           "cameraModules": [
               {
                   "name": "SGX_ISX031_1920X1536_30FPS",
                   ...
               },
               {
                   "name": "SGX_ISX031_1920X1536_30FPS",
                   ...
               },
               {
                   "name": "SGX_ISX031_1920X1536_30FPS",
                   ...
               },
               {
                   "name": "SGX_ISX031_1920X1536_30FPS",
                   ...
               }
           ]
           ...
       }
       ...
   ]
   ```


 3. Basic camera test

   Print Camera Output Frame Rate

   ```
   ## For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R

   ## For CAM1
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x0010" --enable-camera-hal -s -Z -012R

   ## For CAM2
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x0100" --enable-camera-hal -s -Z -012R

   ## For CAM3
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x1000" --enable-camera-hal -s -Z -012R

   ## For CAM4
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0001 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM5
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0010 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM6
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0100 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM7
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x1000 0x0000" --enable-camera-hal -s -Z -012R

   ## All 8 cameras
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x1111 0x1111" --enable-camera-hal -s -Z -012R
   ```

   The mask has one nibble per link: the first number applies to CSI-AB
   (CAM4~CAM7), the second to CSI-CD (CAM0~CAM3).

   For 3G modules (`SG3-ISX031C-GMSL2F-Hxxx`, `SG3S11AFxK`), replace the
   configuration name with the `_3G` variant, for example:

   ```
   ## For CAM0, 3G module
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH_3G -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R
   ```


 4. With on-screen EGL preview

   ```
   ## Example: For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R --egl-display
   ```


 5. Show embedded data (EMB)

   Add `-M` to print the camera metadata together with the embedded data:

   ```
   ## Example: For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx031_gmsl2.json -c SGX_ISX031_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -M -012R --egl-display
   ```

   Example output:

   ```
    Frame Counter: 120
    EMB Frame Counter: 120
    EMB Exposure Valid: 1
    EMB Exposure[0]: 0.009980952
    EMB Gain Valid: 1
    EMB Gain[0]: 7.943282
    EMB WB Valid: 1
    EMB WB[0]: 2.031250 1.000000 1.000000 1.812500
   ```

   | Item | Description |
   | :--- | :--- |
   | `EMB Frame Counter` | Frame counter reported by the camera |
   | `EMB Exposure[0]` | Exposure time in seconds (SP1) |
   | `EMB Gain[0]` | Analog gain (SP1) |
   | `EMB WB[0]` | White balance gains, in R / Gr / Gb / B order |

   The embedded data line is not part of the displayed image, so the preview
   keeps the nominal resolution 1920x1536.


 6. Notes

   * This module has no EEPROM, so the `-e` option does not apply.
   * Use `-012R` for this YUV camera. Do not use `-12`, which enables ISP0 and
     fails for YUV sensors.
   * Right after streaming starts, `EMB Exposure Valid` can be 0 for the first
     frames until the camera has filled the embedded data line.
