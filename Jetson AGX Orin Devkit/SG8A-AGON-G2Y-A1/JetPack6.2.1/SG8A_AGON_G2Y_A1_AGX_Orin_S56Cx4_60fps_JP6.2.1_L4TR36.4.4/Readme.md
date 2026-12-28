#### Jetpack version

* Jetpack 6.2.1

#### Supported Camera Modules
```
Camera Model   Resolution  Output   Frame Rate  GMSL2 Rate  MaxDevices  Frame Sync
S56C           2400*1440V  RAW10      60fps      GMSL2-6G       4          MFP7          
```

#### Quick Bring Up

1. Connect the Camera to the ports on the adapter board.

   CN1 (COAX0/COAX1/COAX2/COAX3)

   CN2 (COAX4/COAX5/COAX6/COAX7)

   The correspondence between COAX ports and device nodes is as follows:

    ```
    PORT                    DeviceTree Node          DEV NODE                    
    CN1(COAX0)               cam_0                 /dev/video0                 
    CN1(COAX1)               cam_1                 /dev/video1                 
    CN1(COAX2)               cam_2                 /dev/video2                 
    CN1(COAX3)               cam_3                 /dev/video3                 
    CN2(COAX4)               cam_4                 /dev/video4                 
    CN2(COAX5)               cam_5                 /dev/video5                 
    CN2(COAX6)               cam_6                 /dev/video6 
    CN2(COAX7)               cam_7                 /dev/video7                 
    ```  

   Note: CN1 and CN2 ports support maximum 2 cameras each, and must be connected to COAX0, COAX2, COAX4, or COAX6 only.

    ![alt text](picture/coax.jpg)

   SG8A-AGON-G2Y-A1 adapt board needs to be powered by 12V.


2. Copy the driver package to the working directory of the Jetson device, such as “/home/nvidia”

   ```
   /home/nvidia/SG8A_AGON_G2Y_A1_AGX_Orin_S56Cx4_60fps_JP6.2.1_L4TR36.4.4
   ```

3. Enter the driver directory, run the script "install.sh"

   ```
   cd SG8A_AGON_G2Y_A1_AGX_Orin_S56Cx4_60fps_JP6.2.1_L4TR36.4.4
   chmod a+x ./install.sh
   sudo ./install.sh
   ```
   

4. Use the "sudo /opt/nvidia/jetson-io/jetson-io.py" command to select the corresponding device

   
   ```
   sudo /opt/nvidia/jetson-io/jetson-io.py

   1.select "Configure Jetson AGX CSI Connector"
   2.select "Configure for compatible hardware"
   3.select "Jetson Sensing SG8A-AGON-G2Y-A1 S56Cx4"
   4.select "Save pin changes"
   5.select "Save and reboot to reconfigure pins"
   ```

5. After the device reboots, run the "load_module.sh" script.
   ```
   sudo ./load_modules.sh
   ```

   After the module is loaded, the device nodes /dev/video0~video7 will be generated.

6. Bring up the camera

   6.1 Install argus_camera
   ```
   sudo apt-get install nvidia-l4t-jetson-multimedia-api
   ```
   After installation, the jetson_multimedia_api folder can be found in the /usr/src directory. Then refer to the documentation "/usr/src/jetson_multimedia_api/argus/README.TXT" to install argus_camera.

   6.2 Bring up S56C Modules

   Start argus_camera in a terminal
   ```
   ## CAM0
   argus_camera -d 0

   ## CAM1
   argus_camera -d 1

   ## CAM2
   argus_camera -d 2

   ## CAM3
   argus_camera -d 3

   ## CAM4
   argus_camera -d 4

   ## CAM5
   argus_camera -d 5

   ## CAM6
   argus_camera -d 6

   ## CAM7
   argus_camera -d 7
   ```
7. Camera Trigger Sync

   7.1 Modify load_modules.sh script and re-run it.
   ```
   v4l2-ctl -d /dev/video0 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video1 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video2 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video3 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video4 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video5 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video6 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   v4l2-ctl -d /dev/video7 -c sensor_mode=0,trig_pin=0x00020007,trig_mode=1
   ```
   trig_mode
   ```
   0 = Master mode, 1 = Slave mode
   ```
   trig_pin
   ```
   0x00020007 (Left to Right):
   0002: Deserializer trigger pin = mfp2
   0007: Serializer trigger pin = mfp7
   ```
   7.2 External Trigger Mode

   External Trigger Port: CN4

   The PIN1(CAM-FSYNC1) and PIN6 correspond to the external trigger signal pin and ground pin respectively. 
   Connect the corresponding pins of the signal generator to these pins.

   ```
   CAM-FSYNC1 Pin Trigger Signal Parameters:
   Frequency: 30 Hz
   Amplitude: 3.3V
   Bias: 1.6V
   Duty Cycle: 10%

   PIN 6: GND
   ```

   7.3 Internal Trigger Mode

   ```
   # Export PWM channel 0
   echo 0 > /sys/class/pwm/pwmchip5/export

   # Set the period to 33333333 (corresponding to 30 Hz)
   echo 33333333 > /sys/class/pwm/pwmchip5/pwm0/period

   # Set the duty cycle
   echo 30000000 > /sys/class/pwm/pwmchip5/pwm0/duty_cycle

   # Enable PWM output
   echo 1 > /sys/class/pwm/pwmchip5/pwm0/enable
   ```

#### Integration with SENSING Driver Source Code

1. Compile Image & dtb
   Refer to the following command to integrate Dtb and Kernel source code to your kernel

```
   cp camera-driver-package/source/hardware Linux_for_Tegra/source/hardware -r
   cp camera-driver-package/source/nvidia-oot Linux_for_Tegra/source/nvidia-oot -r
   ```
2. Go to the root directory of your source code and recompile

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
3. Install the newly generated Image and dtb to your nvidia device and reboot to let them take effect

   ```
   dtb:nvidia-oot/device-tree/platform/generic-dts/dtbs/
   Image: kernel/kernel-jammy-src/arch/arm64/boot/

   tegra-camera.ko:nvidia-oot/drivers/media/platform/tegra/camera/
   nvhost-nvcsi-t194.ko:nvidia-oot/drivers/video/tegra/host/nvcsi/
   ```
4. Copy the image,dtb,ko generated by the above compilation to the corresponding location of jetson

   ```
   sudo cp *.dtbo /boot/
   sudo cp Image /boot/Image
   sudo cp tegra-camera.ko /lib/modules/5.15.148-tegra/updates/drivers/media/platform/tegra/camera/
   sudo cp nvhost-nvcsi-t194.ko /lib/modules/5.15.148-tegra/updates/drivers/video/tegra/host/nvcsi/
   ```
5. Select the device tree you installed

   ```
   sudo /opt/nvidia/jetson-io/jetson-io.py

   1.select "Configure Jetson AGX CSI Connector"
   2.select "Configure for compatible hardware"
   3.select "Jetson Sensing SG8A-AGON-G2Y-A1 S56Cx4"
   4.select "Save pin changes"
   5.select "Save and reboot to reconfigure pins"
   ```
6. Install camera driver

   ```
   sudo insmod ./ko/max96712.ko
   sudo insmod ./ko/s56c.ko
   ```
7. Bring up the camera

   Bring up S56C Modules

   ```
    ## CAM0
    argus_camera -d 0

    ## CAM1
    argus_camera -d 1
    ......
   ```
   