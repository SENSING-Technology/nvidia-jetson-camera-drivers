## How to bring up SG8-ISX028C-G2G Camera Modules

1. Supported Camera Specifications

   | Camera Model | GMSL Rate | Resolution | Frame Rate | Output Format |
   | :--- | :---: | :---: | :---: | :---: |
   | `SG8-ISX028C-G2G-Hxxx` | 6G | 3840x2160 | 30 fps | UYVY (YUV422) |

   * The supplied profile expects one embedded-data line above the image.
   * Each module requires an estimated 4.78 Gbps. Two modules on one MAX96712 would require about 9.56 Gbps, above the 9.0 Gbps budget. For dual capture, select one port from CAM0–CAM3 and one from CAM4–CAM7.

2. Update the JSON configuration file

   Follow the installation steps in the [package README](../Readme.md). Run the commands below from the extracted driver directory.

   **Target file** — [query/trd1_g2a/sgx_isx028c_gmsl2.json](../query/trd1_g2a/sgx_isx028c_gmsl2.json)

   **Parameter Mapping**

   | Parameter | Description |
   | :--- | :--- |
   | `SGX_ISX028C_8CH` | Platform configuration covering eight selectable ports. Use `-m` to select the connected cameras. |
   | `SGX_ISX028C_3840X2160_30FPS` | Single-module definition for ISX028C with MAX96717 |
   | `fsyncMode` | `osc_manual` uses internal MAX96712 synchronization. Use `external` with a matching external trigger signal. |
   | `embeddedTopLines` | The default value is `1`. Match this setting to the module firmware. |

   For firmware that outputs one top EMB line, use the supplied JSON directly. For firmware without EMB, use the [JSON configuration wizard](sgx_sipl_json_set.md). This example generates and tests a CAM0 profile with EMB disabled.

   ```bash
   printf '%s\n' 1 SG8-ISX028C-G2G-Hxxx 0 | python3 SGX-SIPL-JSON-SET.py --trigger I --embstatus dis -o isx028c_no_emb.json
   sudo nvsipl_camera -t isx028c_no_emb.json -c SGMIXED -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R -r 30
   ```

   The remaining examples use the supplied profile with EMB enabled. For a generated profile, use its file name, `-c SGMIXED` and the mask printed by the wizard.

3. Basic camera test

   Print the camera output frame rate. Run one command at a time. The first mask selects CSI-AB (CAM4–CAM7) and the second selects CSI-CD (CAM0–CAM3). Append `-r 30` to run for 30 seconds.

   ```bash
   ## For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R

   ## For CAM1
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0010" --enable-camera-hal -s -Z -012R

   ## For CAM2
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0100" --enable-camera-hal -s -Z -012R

   ## For CAM3
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x1000" --enable-camera-hal -s -Z -012R

   ## For CAM4
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0001 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM5
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0010 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM6
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0100 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM7
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x1000 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM0 and CAM4 together
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0001 0x0001" --enable-camera-hal -s -Z -012R
   ```

4. With on-screen EGL preview

   Run this CAM0 example from a graphical desktop session.

   ```bash
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R --egl-display
   ```

5. Show embedded data (EMB)

   Add `-M` to print metadata during capture. The camera firmware must supply the embedded line. The displayed image remains 3840x2160.

   ```bash
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R -M -r 30
   ```

6. Show EEPROM data (Internal parameters)

   The profile specifies a BR24H128 EEPROM at address `0x50`. Use `-e` to request EEPROM data from CAM0.

   ```bash
   sudo nvsipl_camera -t query/trd1_g2a/sgx_isx028c_gmsl2.json -c SGX_ISX028C_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R -e
   ```

7. Notes

   * Keep `--enable-camera-hal` and `-012R` for YUV capture. The supplied query adapter converts the `raw16` and `rggb` placeholders in the JSON to YUV422 and UYVY at runtime.
   * If capture fails, check the selected port, link rate, trigger source and firmware EMB setting before testing a second camera.
