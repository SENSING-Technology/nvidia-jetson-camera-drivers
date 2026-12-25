## How to bring up SGX-YUV-GMSL2 Camera Modules

For ISX028C with embedded lines use the [dedicated EMB profile](sgx_isx028c_gmsl2.md). For SHF3H at 60 fps use the [ISX031 guide](sgx_isx031_gmsl2.md).

1. Supported Camera Specifications

    | Camera Model | GMSL Rate | Resolution |
    | :--- | :---: | :---: |
    | `SG2-IMX390C-5200-G2A-Hxxx` | 6G | 1920x1080 |
    | `SG2-AR0233-5200-G2A-Hxxx` | 6G | 1920x1080 |
    | `SHF2GY` | 6G | 1920x1200 |
    | `SHF3L` | 6G | 1920x1536 |
    | `SHF3H` | 6G | 1920x1536 |
    | `M3A` | 6G | 1920x1536 |
    | `SG3-ISX031C-GMSL2-Hxxx` | 6G | 1920x1536 |
    | `SG3-ISX031C-GMSL2F-Hxxx` | 3G | 1920x1536 |
	| `SG3S11AFxK` | 3G | 1920x1536 |
    | `SG5-IMX490C-5300-GMSL2-Hxxx` | 6G | 2880x1860 |
    | `OMSBDAAN-AA` | 6G | 2592x1944 |
    | `SG8S-AR0820C-5300-G2A-Hxxx` | 6G | 3840x2160 |
    | `SG8-OX08DC-5300-G2G-Hxxx` | 6G | 3840x2160 |
    | `SG8-ISX028C-G2G-Hxxx` | 6G | 3840x2160 |


 2. Update the JSON configuration file

    Update the JSON configuration file based on the connected camera's model and specifications.

    **Target file:** `query/trd1_g2a/sgx_yuv_gmsl2.json`

    **Parameter Mapping:**
    * `SGX_YUV_GMSL2_1M_3G`: 1280x960 resolution, 3G mode
    * `SGX_YUV_GMSL2_2M`: 1920x1080 resolution, 6G mode
    * `SGX_YUV_GMSL2_2M_3G`: 1920x1080 resolution, 3G mode
    * `SGX_YUV_GMSL2_3M`: 1920x1536 resolution, 6G mode
    * `SGX_YUV_GMSL2_3M_3G`: 1920x1536 resolution, 3G mode
    * `SGX_YUV_GMSL2_5M`: 2880x1860 resolution, 6G mode
    * `SGX_YUV_GMSL2_5M_2592x1944` :2592x1944 resolution, 6G mode
    * `SGX_YUV_GMSL2_8M`: 3840x2160 resolution, 6G mode
    * `SGX_YUV_GMSL2_1920x1200`: 1920X1200 resolution, 6G mode
    * `SGX_YUV_GMSL2_ISX028C`: 3840x2160 resolution, 6G mode, only for SG8-ISX028C-G2G-Hxxx


    Example configuration structure:

    ```
    "cameraConfigs": [
        {
            "name": "SGX_YUV_GMSL2_8CH",
            ...
            "cameraModules": [
                {
                    "name": "SGX_YUV_GMSL2_2M",
                    ...
                },
                {
                    "name": "SGX_YUV_GMSL2_2M",
                    ...
                },
                {
                    "name": "SGX_YUV_GMSL2_2M",
                    ...
                },
                {
                    "name": "SGX_YUV_GMSL2_2M",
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
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R

    ## For CAM1
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x0010" --enable-camera-hal -s -Z -012R

    ## For CAM2
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x0100" --enable-camera-hal -s -Z -012R

    ## For CAM3
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x1000" --enable-camera-hal -s -Z -012R

    ## For CAM4
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0001 0x0000" --enable-camera-hal -s -Z -012R

    ## For CAM5
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0010 0x0000" --enable-camera-hal -s -Z -012R

    ## For CAM6
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0100 0x0000" --enable-camera-hal -s -Z -012R

    ## For CAM7
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x1000 0x0000" --enable-camera-hal -s -Z -012R
    ```

4. With on-screen EGL preview

    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R --egl-display
    ```

5. Show EEPROM data (Internal parameters)
    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/sgx_yuv_gmsl2.json -c SGX_YUV_GMSL2_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -012R -e
    ```
