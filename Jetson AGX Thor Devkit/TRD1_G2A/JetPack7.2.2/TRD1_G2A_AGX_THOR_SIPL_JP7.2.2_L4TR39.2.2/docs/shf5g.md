## How to bring up SHF5G Camera Module

1. Basic camera test

    Print Camera Output Frame Rate

    ```
    ## For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -12

    ## For CAM1
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x0010" --enable-camera-hal -s -Z -12

    ## For CAM2
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x0100" --enable-camera-hal -s -Z -12

    ## For CAM3
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x1000" --enable-camera-hal -s -Z -12

    ## For CAM4
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0001 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM5
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0010 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM6
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0100 0x0000" --enable-camera-hal -s -Z -12

    ## For CAM7
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x1000 0x0000" --enable-camera-hal -s -Z -12
    ```

2. With on-screen EGL preview

    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -12 --egl-display
    ```

3. Show EEPROM data (Internal parameters)
    ```
    ## Example: For CAM0
    sudo nvsipl_camera -t query/trd1_g2a/shf5g.json -c SHF5G_8CH -m "0x0000 0x0001" --enable-camera-hal -s -Z -12 -e
    ```

4. External trigger

    The supplied JSON defaults to `osc_manual`, which supplies an internal
    30Hz trigger. To use an external signal, change `fsyncMode` to `external`
    in the `cameraConfigs` entry named `SHF5G`, then use the commands above.

    SHF5G CAM0 validation on 2026-12-15, with the corrected FPS application:

    | External signal | 120-second capture |
    | --- | --- |
    | 20Hz, 10% duty cycle (5ms high) | 2400 frames, no drops/discontinuities, no SOF intervals below 45ms |
    | 20Hz, 1% duty cycle (0.5ms high) | 2414 frames, including intermittent approximately 33.3ms SOF intervals |

    Use 10% duty cycle to reproduce the tested 20Hz configuration. Direct
    serializer-GPIO tests at both pulse widths were stable, so the precise
    cause in the external-input/forwarding path remains unconfirmed. These
    measurements do not establish a minimum pulse width for other cameras
    or trigger frequencies.
