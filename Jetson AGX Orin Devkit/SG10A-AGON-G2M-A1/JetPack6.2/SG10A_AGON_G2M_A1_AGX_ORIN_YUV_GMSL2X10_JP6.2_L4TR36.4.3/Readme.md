#### Jetpack version

* Jetpack 6.2 (Jetson Linux R36.4.3)

#### Supported SENSING Camera Modules

* SG2-IMX390C-5200-G2A-Hxxx

  * supports up to 10 cameras running at the same time

* SG2-AR0233-5200-G2A-Hxxx

  * supports up to 10 cameras running at the same time

* SG2-OX03CC-5200-GMSL2F-Hxxx

  * supports up to 10 cameras running at the same time

* SG3-ISX031C-GMSL2-Hxxx

  * supports up to 10 cameras running at the same time

* SG3-ISX031C-GMSL2F-Hxxx

  * supports up to 10 cameras running at the same time
 
* M3A

  * supports up to 10 cameras running at the same time

* SG8S-AR0820C-5300-G2A-Hxxx

  * supports up to 8 cameras running at the same time


* SYW2G

  * supports up to 10 cameras running at the same time

#### Quick Bring Up

1. Copy the driver package to a working directory on the Jetson device, for example `/home/nvidia`:

   ```
   /home/nvidia/SG10A_AGON_G2M_A1_AGX_ORIN_YUV_GMSL2X10_JP6.2_L4TR36.4.3
   ```

2. Enter the driver directory and run the `install.sh` script:

   ```
   cd SG10A_AGON_G2M_A1_AGX_ORIN_YUV_GMSL2X10_JP6.2_L4TR36.4.3
   chmod a+x ./install.sh
   ./install.sh
   ```

3. Use the `sudo /opt/nvidia/jetson-io/jetson-io.py` command to select the corresponding device tree:

   ```
   sudo /opt/nvidia/jetson-io/jetson-io.py

   1. Select "Configure Jetson AGX CSI Connector"
   2. Select "Configure for compatible hardware"
   3. Select "Jetson Sensing SG10A_AGON_G2M_A1 YUV GMSL2x10"
   4. Select "Save pin changes"
   5. Select "Save and reboot to reconfigure pins"
   ```

4. After the device reboots, modify the settings at the end of the `load_modules.sh` file.

   The last section of `load_modules.sh` uses `v4l2-ctl` to set the working mode of every camera channel:

   ```
   v4l2-ctl -d /dev/video0 -c sensor_mode=1,gmsl_mode=0,trig_mode=2
   v4l2-ctl -d /dev/video1 -c sensor_mode=1,gmsl_mode=0,trig_mode=2
   ...
   v4l2-ctl -d /dev/video9 -c sensor_mode=1,gmsl_mode=0,trig_mode=2
   ```

   Adjust these lines so that they match your camera configuration. Normally all channels use the same values; if only part of the channels are used, keep only the lines for the corresponding `/dev/videoX` nodes.

   * `sensor_mode`: selects the output resolution by index.

     | `sensor_mode` | Resolution |
     | :-----------: | :--------: |
     |       0       |  1280x720  |
     |       1       | 1920x1080  |
     |       2       | 1920x1536  |
     |       3       | 2880x1860  |
     |       4       | 3840x2160  |
     |       5       | 1920x1200  |

   * `gmsl_mode`: selects the GMSL link rate.

     | `gmsl_mode` | Description    |
     | :---------: | :------------- |
     |      0      | 6G GMSL Mode   |
     |      1      | 3G GMSL Mode   |

   * `trig_mode`: selects the trigger source for camera synchronization.

     | `trig_mode` | Description                                     |
     | :---------: | :---------------------------------------------- |
     |      0      | No sync trigger used                            |
     |      2      | Use the AGX Orin trigger signal for camera sync |

5. Install the `v4l-utils` and `busybox` packages, then run the `load_modules.sh` script:

   ```
   sudo apt update
   sudo apt-get install v4l-utils busybox
   sudo ./load_modules.sh
   ```

   The script prompts for a frame rate (10 / 15 / 20 / 30 / 60 Hz), which is used for the trigger PWM signal. Press `Enter` to accept the default value of 30 Hz.

   After the module is loaded, the device nodes `/dev/video0` to `/dev/video9` are generated.

6. Bring up the camera:

   ```
   ## Video0
   gst-launch-1.0 v4l2src device=/dev/video0 ! xvimagesink -ev

   ## Video1
   gst-launch-1.0 v4l2src device=/dev/video1 ! xvimagesink -ev

   ## Video2
   gst-launch-1.0 v4l2src device=/dev/video2 ! xvimagesink -ev

   ## Video3
   gst-launch-1.0 v4l2src device=/dev/video3 ! xvimagesink -ev

   ## Video4
   gst-launch-1.0 v4l2src device=/dev/video4 ! xvimagesink -ev

   ## Video5
   gst-launch-1.0 v4l2src device=/dev/video5 ! xvimagesink -ev

   ## Video6
   gst-launch-1.0 v4l2src device=/dev/video6 ! xvimagesink -ev

   ## Video7
   gst-launch-1.0 v4l2src device=/dev/video7 ! xvimagesink -ev

   ## Video8
   gst-launch-1.0 v4l2src device=/dev/video8 ! xvimagesink -ev

   ## Video9
   gst-launch-1.0 v4l2src device=/dev/video9 ! xvimagesink -ev
   ```

#### Integration with SENSING Driver Source Code

1. Compile the Image and the DTB files.
   Refer to the following commands to integrate the DTB files and the kernel source code into your kernel:

   ```
   cp camera-driver-package/source/hardware Linux_for_Tegra/source/hardware -r
   cp camera-driver-package/source/kernel Linux_for_Tegra/source/kernel -r
   cp camera-driver-package/source/nvidia-oot Linux_for_Tegra/source/nvidia-oot -r
   ```

2. Go to the root directory of your source code and recompile:

   ```
   cd <install-path>/Linux_for_Tegra/source
   export CROSS_COMPILE_AARCH64=toolchain-path/bin/aarch64-buildroot-linux-gnu-
   export KERNEL_HEADERS=$PWD/kernel/kernel-jammy-src
   export INSTALL_MOD_PATH=<install-path>/Linux_for_Tegra/rootfs/
   make -C kernel
   make modules
   make dtbs
   sudo -E make install -C kernel

   cp kernel/kernel-jammy-src/arch/arm64/boot/Image <install-path>/Linux_for_Tegra/kernel/Image
   cp nvidia-oot/device-tree/platform/generic-dts/dtbs/* <install-path>/Linux_for_Tegra/kernel/dtb/
   ```

3. Install the newly generated Image and DTB files on your NVIDIA device, then reboot to let them take effect:

   ```
   dtb:nvidia-oot/device-tree/platform/generic-dts/dtbs/
   Image: kernel/kernel-jammy-src/arch/arm64/boot/

   tegra-camera.ko:nvidia-oot/drivers/media/platform/tegra/camera/
   nvhost-nvcsi-t194.ko:nvidia-oot/drivers/video/tegra/host/nvcsi/
   ```

4. Copy the Image, DTB files and kernel modules generated above to the corresponding locations on the Jetson device:

   ```
   sudo cp *.dtbo /boot/
   sudo cp Image /boot/Image
   sudo cp tegra-camera.ko /lib/modules/5.15.148-tegra/updates/drivers/media/platform/tegra/camera/
   sudo cp nvhost-nvcsi-t194.ko /lib/modules/5.15.148-tegra/updates/drivers/video/tegra/host/nvcsi/
   ```

5. Select the device tree you installed:

   ```
   sudo /opt/nvidia/jetson-io/jetson-io.py

   1. Select "Configure Jetson AGX CSI Connector"
   2. Select "Configure for compatible hardware"
   3. Select "Jetson Sensing SG10A_AGON_G2M_A1 YUV GMSL2x10"
   4. Select "Save pin changes"
   5. Select "Save and reboot to reconfigure pins"
   ```

6. Install the camera driver:

   ```
   insmod ko/sgx-yuv-gmsl2.ko
   ```

7. Bring up the camera:

   ```
   ## Video0
   v4l2-ctl -d /dev/video0 -c sensor_mode=?,gmsl_mode=?,trig_mode=?
   gst-launch-1.0 v4l2src device=/dev/video0 ! xvimagesink -ev

   ## Video1
   v4l2-ctl -d /dev/video1 -c sensor_mode=?,gmsl_mode=?,trig_mode=?
   gst-launch-1.0 v4l2src device=/dev/video1 ! xvimagesink -ev
   ...
   ```

   Refer to step 4 of the "Quick Bring Up" section for the valid values of `sensor_mode`, `gmsl_mode` and `trig_mode`.
