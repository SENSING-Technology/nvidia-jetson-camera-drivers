#!/bin/bash

# update ko
sudo cp ko/tegra-camera.ko /lib/modules/6.8.12-1029-tegra/updates/drivers/media/platform/tegra/camera/
sudo cp ko/nvhost-nvcsi.ko /lib/modules/6.8.12-1029-tegra/updates/drivers/video/tegra/host/nvcsi/
sudo rm -rf /lib/modules/6.8.12-1029-tegra/updates/drivers/media/i2c/max96712.ko

# add dtbo
sudo cp dts/tegra264-camera-sgcamx8-overlay.dtbo /boot/
# yuv camers
sudo cp dts/tegra264-camera-sgcam-yuv-gmslx8-overlay.dtbo /boot/

# upgrade Image
sudo cp boot/Image /boot/Image

sync
