## How to bring up GW5 YUV Camera Modules

 1. Supported Camera Specifications

   | Camera Model | GMSL Rate | Resolution |
   | :--- | :---: | :---: |
   | `SG2-IMX390C-5200-G2A-Hxxx` | 6G | 1920x1080 |
   | `SG2-AR0233-5200-G2A-Hxxx` | 6G | 1920x1080 |
   | `SHF2GY` | 6G | 1920x1200 |
   | `SG5-IMX490C-5300-GMSL2-Hxxx` | 6G | 2880x1860 |
   | `SG8S-AR0820C-5300-G2A-Hxxx` | 6G | 3840x2160 |
   | `SG8-OX08DC-5300-G2G-Hxxx` | 6G | 3840x2160 |

   * Output format: UYVY (YUV422), 30 fps.
   * Maximum 8 monocular modules.


 2. Update the JSON configuration file

   Install the driver package first, then choose the configuration that matches
   the connected camera.

   ```
   cd /home/nvidia/guo/TRD1_G2A_AGX_THOR_SIPL_JP7.2_L4TR39.2
   sudo ./install.sh
   sudo nvpmodel -m 0
   sudo jetson_clocks
   ```

   **Target file:** `query/trd1_g2a/gw5_yuv_gmsl2.json`

   **Parameter Mapping:**
   * `GW5_YUV_1920x1080_30FPS`: 1920x1080 resolution
   * `GW5_YUV_1920x1200_30FPS`: 1920x1200 resolution
   * `GW5_YUV_2880x1860_30FPS`: 2880x1860 resolution
   * `GW5_YUV_2592x1944_30FPS`: 2592x1944 resolution
   * `GW5_YUV_3840x2160_30FPS`: 3840x2160 resolution
   * `GW5_YUV_8CH_<resolution>_30FPS`: 8-camera configuration for the given resolution, for example `GW5_YUV_8CH_1920x1080_30FPS`

   Example configuration structure:

   ```
   "cameraConfigs": [
       {
           "name": "GW5_YUV_8CH_1920x1080_30FPS",
           ...
           "cameraModules": [
               {
                   "name": "GW5_YUV_1920x1080_30FPS",
                   ...
               },
               {
                   "name": "GW5_YUV_1920x1080_30FPS",
                   ...
               },
               {
                   "name": "GW5_YUV_1920x1080_30FPS",
                   ...
               },
               {
                   "name": "GW5_YUV_1920x1080_30FPS",
                   ...
               }
           ]
           ...
       }
       ...
   ]
   ```


 3. Basic camera test

   Print Camera Output Frame Rate. The examples below use the 1920x1080
   configuration; switch resolution by changing `-c` only.

   ```
   ## For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R

   ## For CAM1
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0010" --enable-camera-hal -s -Z -012R

   ## For CAM2
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0100" --enable-camera-hal -s -Z -012R

   ## For CAM3
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x1000" --enable-camera-hal -s -Z -012R

   ## For CAM4
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0001 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM5
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0010 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM6
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0100 0x0000" --enable-camera-hal -s -Z -012R

   ## For CAM7
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x1000 0x0000" --enable-camera-hal -s -Z -012R

   ## All 8 cameras
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x1111 0x1111" --enable-camera-hal -s -Z -012R
   ```

   Other resolutions:

   ```
   -c GW5_YUV_8CH_1920x1200_30FPS
   -c GW5_YUV_8CH_2880x1860_30FPS
   -c GW5_YUV_8CH_2592x1944_30FPS
   -c GW5_YUV_8CH_3840x2160_30FPS
   ```

   The mask has one nibble per link: the first number applies to CSI-AB
   (CAM4~CAM7), the second to CSI-CD (CAM0~CAM3).


 4. With on-screen EGL preview

   ```
   ## Example: For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R --egl-display
   ```


 5. Show EEPROM data (Internal parameters)

   ```
   ## Example: For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R -e
   ```


 6. Show embedded data (EMB)

   Add `-M` to print the camera metadata together with the embedded data:

   ```
   ## Example: For CAM0
   sudo nvsipl_camera -t query/trd1_g2a/gw5_yuv_gmsl2.json -c GW5_YUV_8CH_1920x1080_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -M -012R --egl-display
   ```

   Example output:

   ```
    Frame Counter: 302
    EMB Frame Counter: 303
    EMB Exposure Valid: 1
    EMB Exposure[0]: 0.007544
    EMB Gain Valid: 1
    EMB Gain[0]: 1.000000
    EMB WB Valid: 0
   ```

   | Item | Description |
   | :--- | :--- |
   | `EMB Frame Counter` | Frame counter reported by the camera |
   | `EMB Exposure[0]` | Exposure time in seconds (SP1) |
   | `EMB Gain[0]` | Sensor gain |
   | `EMB WB Valid` | Always 0; GW5 does not report white balance |

   The embedded data line is not part of the displayed image, so the preview
   keeps the nominal resolution of the selected configuration.
