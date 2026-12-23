#### Jetpack version

* Jetpack 7.2.2

#### Supported Camera Modules
```
Camera Model                        Camera Type      Resolution   Frame Rate     Data Format      GMSL2 Rate   Trigger Pin     MaxDevices
SG2-AR0233C-5200-G2A-Hxxx            Monocular       1920*1080U    30fps           UYVY            6Gbps          mfp7              8
SG2-IMX390C-5200-G2A-Hxxx            Monocular       1920*1080U    30fps           UYVY            6Gbps          mfp7              8
SG3S-ISX031C-GMSL2F-Hxxx             Monocular       1920*1536U    30fps           UYVY            3Gbps          mfp7              8
SG3S-ISX031C-GMSL2-Hxxx              Monocular       1920*1536U    30fps           UYVY            6Gbps          mfp7              8
SG5-IMX490C-5300-GMSL2-Hxxx          Monocular       2880*1860U    30fps           UYVY            6Gbps          mfp8              6
SG8S-AR0820C-5300-G2A-Hxxx           Monocular       3840*2160U    30fps           UYVY            6Gbps          mfp7              4
SG8-OX08BC-5300-GMSL2-Hxxx           Monocular       3840*2160U    30fps           UYVY            6Gbps          mfp8              4
SG8-ISX028C-G2G-Hxxx                 Monocular       3840*2160U    30fps           UYVY            6Gbps          mfp7              4
SYF3L                                Monocular       1920*1536U    30fps           UYVY            3Gbps          mfp7              8
SG3S11AFLK                           Monocular       1920*1536U    30fps           UYVY            3Gbps          mfp7              8
M3A                                  Monocular       1920*1536U    30fps           UYVY            6Gbps          mfp7              8
SHW3H                                Monocular       1920*1536U    60fps           UYVY            6Gbps          mfp7              4
SHF3L                                Monocular       1920*1536U    30fps           UYVY            6Gbps          mfp7              8 
SG1S-OX01GC-G1G                      Monocular       1280*960U     30fps           UYVY            GMSL1          mfp0              8
```

#### Quick Bring Up
1. Flashing

    Since NVIDIA's official pinmux definitions do not enable the I2C functionality for I2C9, nor do they enable GPIO functionality for CAM0_PWDN and CAM1_PWDN, it is necessary to modify the pinmux definitions and re-flash the device.

    Copy and replace the files in source/Linux_for_Tegra/bootloader/ from the driver package to $work_path/Linux_for_Tegra/bootloader/
    
2. Connect the Camera to the ports on the adapter board.

   ```
   CN2 (CAM0/CAM1/CAM2/CAM3)
   CN1 (CAM4/CAM5/CAM6/CAM7)

   Note: Stereo camera needs an even port (CAM0/2/4/6) and the next port must be free.
   Due to the EEPROM address remapping introduced in this version, only one stereo camera is supported per port group. Specifically, for CAM0-CAM3, either CAM0 or CAM2 can be used, but they cannot be used at the same time; the same restriction applies to CAM4-CAM7.
   ```
   ![alt text](picture/cam.png)

   The correspondence between CAM ports and device nodes is as follows:

    ```
    PORT                    DeviceTree Node          DEV NODE                    
    CN2(CAM0)               cam_0                    /dev/video0                
    CN2(CAM1)               cam_1                    /dev/video1                 
    CN2(CAM2)               cam_2                    /dev/video2                 
    CN2(CAM3)               cam_3                    /dev/video3                 
    CN1(CAM4)               cam_4                    /dev/video4                 
    CN1(CAM5)               cam_5                    /dev/video5                 
    CN1(CAM6)               cam_6                    /dev/video6 
    CN1(CAM7)               cam_7                    /dev/video7                 
    ```
   ![alt text](picture/image-cn.jpg)

   SG8A-AGTH-G2Y-A1 adapt board needs to be powered by 12V.
   
3. Copy the driver package to the working directory of the Jetson device, such as "/home/nvidia"

   ```
   /home/nvidia/TRD1_G2A_GMSL2x8_JP7.2.2_L4TR39.2.2
   ```

4. Install the kernel image and camera overlay file

   ```
cd TRD1_G2A_GMSL2x8_JP7.2.2_L4TR39.2.2
   chmod a+x *
   ./install.sh
   ```
   
6. Use the "sudo /opt/nvidia/jetson-io/jetson-io.py" command to select the camera overlay file

   ```
   sudo /opt/nvidia/jetson-io/jetson-io.py

   1.select "Configure Jetson AGX CSI Connector"
   2.select "Configure for compatible hardware"
   3.select "Jetson Sensing SG8A_AGTH_G2Y_A1 GMSLx8"
   4.select "Save pin changes"
   5.select "Save and reboot to reconfigure pins"
   ```

7. After the device reboot, run the script "load_modules_yuv.sh".

   7.1 Run the script "load_modules_yuv.sh".

   ```
   sudo ./load_modules_yuv.sh
   ```
   After the module is loaded, the device nodes /dev/video0~video7 will be generated.

   7.2 Mixed use of GMSL1 mode cameras and GMSL2mode cameras

   If you wish to use the mixed mode, we have provided the following methods in the driver for your use.

   a.Determine the corresponding mode for each camera channel, where GMSL1 is represented by (0) GMSL2_6G by (1) GMSL2_3G (2)

   b.Load the driver manually according to the actual situation.

   ```
   sudo insmod ./ko/max96712.ko
   sudo insmod ko/sgx-yuv-gmsl2.ko GMSLMODE_0=1,1,0,0 GMSLMODE_1=0,0,2,2
   ```

   GMSLMODE_0 represents the first input channel. The value `1,1,0,0` indicates that the first and second cameras operate in GMSL2_6G mode, while the third and fourth cameras operate in GMSL1 mode.

   GMSLMODE_1 represents the second input channel. The value 0,0,2,2 indicates that the fifth and sixth cameras operate in GMSL1 mode, while the seventh and eighth cameras operate in GMSL2_3G mode.

8. Bring up the camera

   Set YUV camera format
   
   ```
   v4l2-ctl -d /dev/video* -c sensor_mode=1,trig_pin=0x00020007,trig_mode=0
   ```

   **/dev/video***: For the corresponding video node

   **sensor_mode**: Different YUV camera resolutions

   SG1S-OX01GC-G1G-Hxxx: sensor_mode=0
   
   SG2-IMX390C-5200-G2-Hxxx,SG2-AR0233-5200-G-Hxxx: sensor_mode=1
   
   SG3S-ISX031C-GMSL2F-Hxxx, SG3S-ISX031C-GMSL2-Hxxx, SYF3L, SG3S11AFLK, SHF3L, M3A, SHW3H: sensor_mode=2 (If you need to parse the EMB, sensor-mode=3 is required)
   
   SG5-IMX490C-5300-GMSL2-Hxxx: sensor_mode=4

   SG8S-AR0820-5200-G2A-Hxxx,SG8-OX08BC-5300-GMSL2-Hxxx: sensor_mode=5

   SG8-ISX028C-G2G-Hxxx: sensor_mode=7

   **trig_pin, trig_mode**: The trigger mode will be used. Now, it will be set to the default settings.

   Run gst-launch-1.0 in a terminal.

   ```
   ## CAM0
   gst-launch-1.0 v4l2src device=/dev/video0 ! xvimagesink -ev
   
   ## CAM1
   gst-launch-1.0 v4l2src device=/dev/video1 ! xvimagesink -ev
   
   ## CAM2
   gst-launch-1.0 v4l2src device=/dev/video2 ! xvimagesink -ev
   
   ## CAM3
   gst-launch-1.0 v4l2src device=/dev/video3 ! xvimagesink -ev
   
   ## CAM4
   gst-launch-1.0 v4l2src device=/dev/video4 ! xvimagesink -ev
   
   ## CAM5
   gst-launch-1.0 v4l2src device=/dev/video5 ! xvimagesink -ev
   
   ## CAM6
   gst-launch-1.0 v4l2src device=/dev/video6 ! xvimagesink -ev

   ## CAM7
   gst-launch-1.0 v4l2src device=/dev/video7 ! xvimagesink -ev
   ```

9. Camera Trigger Sync

   9.1 Enable camera slave Mode

   Below is a reference configuration to enable camera slave mode:

   ```
   # For SG1S-OX01GC-G1G-Hxxx module
   v4l2-ctl -d /dev/video* -c sensor_mode=0,trig_pin=0x00020000,trig_mode=2

   For SG5-IMX490C-5300-GMSL2-Hxxx
   v4l2-ctl -d /dev/video* -c sensor_mode=4,trig_pin=0x00020008,trig_mode=2

   # For other camera modules
   v4l2-ctl -d /dev/video* -c sensor_mode=*,trig_pin=0x00020007,trig_mode=2
   ```

   These configurations are interpreted as follows:

   ```
   trig_mode:0 = Master mode, 2 = Slave mode
   ```

   ```
   trig_pin:
   0x00020000 (Left to Right):
      0002: Deserializer trigger pin = mfp2
      0000: Serializer trigger pin = gpo
   
   0x00020007 (Left to Right):
   0002: Deserializer trigger pin = mfp2
      0007: Serializer trigger pin = mfp7
   
   0x00020008 (Left to Right):
   0002: Deserializer trigger pin = mfp2
      0008: Serializer trigger pin = mfp8
   ```


   9.2 External Trigger Mode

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


   9.3 Internal Trigger Mode

   ```
   # Export PWM channel 0

   echo 0 > /sys/class/pwm/pwmchip4/export

   # Set the period to 33333333 (corresponding to 30 Hz)

   echo 33333333 > /sys/class/pwm/pwmchip4/pwm0/period

   # Set the duty cycle

   echo 30000000 > /sys/class/pwm/pwmchip4/pwm0/duty_cycle

   # Enable PWM output

   echo 1 > /sys/class/pwm/pwmchip4/pwm0/enable
   ```
