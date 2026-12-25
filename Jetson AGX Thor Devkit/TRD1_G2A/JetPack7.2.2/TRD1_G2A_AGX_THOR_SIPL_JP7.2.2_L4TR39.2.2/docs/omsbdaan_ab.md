## How to bring up OMSBDAAN-AB Camera Module

The RGB and IR channels each output 30 fps. Internal sync runs at 60 Hz. For the monocular model use [OMSBDAAN-AA](sgx_yuv_gmsl2.md).

The camera can only be connected to the CAM0/CAM2/CAM4/CAM6 ports.

 1. Basic camera test

    Print Camera Output Frame Rate

    ```
    ## For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/omsbdaan_ab.json   -c OMSBDAAN_AB_2CH_2592X1800_60FPS -m "0x0000 0x0001"   --enable-camera-hal -s -Z -012R

    ## For CAM2
    sudo nvsipl_camera -t query/trd1_g2a/omsbdaan_ab.json   -c OMSBDAAN_AB_2CH_2592X1800_60FPS -m "0x0000 0x0100"   --enable-camera-hal -s -Z -012R

    ## For CAM4
    sudo nvsipl_camera -t query/trd1_g2a/omsbdaan_ab.json   -c OMSBDAAN_AB_2CH_2592X1800_60FPS -m "0x0001 0x0000"   --enable-camera-hal -s -Z -012R

    ## For CAM6
    sudo nvsipl_camera -t query/trd1_g2a/omsbdaan_ab.json   -c OMSBDAAN_AB_2CH_2592X1800_60FPS -m "0x0100 0x0000"   --enable-camera-hal -s -Z -012R
    ```

2. With on-screen EGL preview

    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/omsbdaan_ab.json   -c OMSBDAAN_AB_2CH_2592X1800_60FPS -m "0x0000 0x0001"   --enable-camera-hal -s -Z -012R --egl-display
    ```
