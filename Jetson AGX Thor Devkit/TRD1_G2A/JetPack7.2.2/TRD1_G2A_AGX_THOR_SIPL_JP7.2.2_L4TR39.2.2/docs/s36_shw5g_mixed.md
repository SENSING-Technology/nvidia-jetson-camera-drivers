## How to bring up S36x1 + SHW5Gx2 Camera Module

### Choose one wiring option

| Controller | Stereo S36 | Leave empty | Two SHW5G modules | Mask |
|---|---|---|---|---|
| CD | CAM0 | CAM1 | CAM2 and CAM3 | `0x0000 0x1101` |
| AB | CAM4 | CAM5 | CAM6 and CAM7 | `0x1101 0x0000` |

1. Basic camera test

   Print Camera Output Frame Rate

   ```
   sudo nvsipl_camera -t query/trd1_g2a/s36_shw5g_mixed.json -c S36_1_SHW5G_2 -m "0x0000 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output

   sudo nvsipl_camera -t query/trd1_g2a/s36_shw5g_mixed.json -c S36_1_SHW5G_2 -m "0x1101 0x0000" --enable-camera-hal -s -Z --mixed-yuv-output
   ```
2. With on-screen EGL preview

   ```
   sudo nvsipl_camera -t query/trd1_g2a/s36_shw5g_mixed.json -c S36_1_SHW5G_2 -m "0x0000 0x1101" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display

   sudo nvsipl_camera -t query/trd1_g2a/s36_shw5g_mixed.json -c S36_1_SHW5G_2 -m "0x1101 0x0000" --enable-camera-hal -s -Z --mixed-yuv-output --egl-display
   ```
