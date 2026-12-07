## How to bring up SHW2G Camera Module

 1. Basic camera test

    Print Camera Output Frame Rate (1920x1200, 30fps)

    For 60fps, replace `SHW2G_8CH_30FPS` with `SHW2G_8CH_60FPS`.

    ```
    ## For CAM0
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -12

    ## For CAM1
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x0010" --enable-camera-hal -s -Z -12

    ## For CAM2
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x0100" --enable-camera-hal -s -Z -12

    ## For CAM3
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x1000" --enable-camera-hal -s -Z -12

    ## For CAM4
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0001 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM5
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0010 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM6
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0100 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM7
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x1000 0x0000" --enable-camera-hal -s -Z -12
    ```

2. With on-screen EGL preview


    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -12 --egl-display
    ```

3. Show EEPROM data (Internal parameters)
    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/sg8a_agon_g2y_a1/shw2g.json -c SHW2G_8CH_30FPS -m "0x0000 0x0001" --enable-camera-hal -s -Z -12 -e
    ```
