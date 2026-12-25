## How to bring up S56Cx1 + SHF3Lx2 Camera Module

### Choose one wiring option

| Controller | Stereo S56C | Leave empty | Two SHF3L modules | Mask |
|---|---|---|---|---|
| CD | CAM0 | CAM1 | CAM2 and CAM3 | `0x0000 0x1101` |
| AB | CAM4 | CAM5 | CAM6 and CAM7 | `0x1101 0x0000` |

1. Basic camera test

    Print Camera Output Frame Rate

    ```
    sudo nvsipl_camera -t query/trd1_g2a/s56c_shf3l_mixed.json -c S56C_1_SHF3L_2 -m "0x0000 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output

    sudo nvsipl_camera -t query/trd1_g2a/s56c_shf3l_mixed.json -c S56C_1_SHF3L_2 -m "0x1101 0x0000" --enable-camera-hal -s -Z --mixed-yuv-output
    ```

2. With on-screen EGL preview

    ```
    sudo nvsipl_camera -t query/trd1_g2a/s56c_shf3l_mixed.json -c S56C_1_SHF3L_2 -m "0x0000 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display

    sudo nvsipl_camera -t query/trd1_g2a/s56c_shf3l_mixed.json -c S56C_1_SHF3L_2 -m "0x1101 0x0000" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
    ```
