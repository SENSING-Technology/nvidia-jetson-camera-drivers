#!/bin/bash

red_print(){
    echo -e "\e[1;31m$1\e[0m"
}
green_print(){
    echo -e "\e[1;32m$1\e[0m"
}

## Check if v4l2-ctl exists
if ! command -v v4l2-ctl >/dev/null 2>&1; then
        red_print "v4l2-ctl not found, installing v4l-utils..."
        sudo apt update
        sudo apt install -y v4l-utils
fi


## Set MIPI_MCLK0 and MIPI_MCLK1 as GPIO mode
sudo busybox devmem 0x810c2810a8 w 0x203000
sudo busybox devmem 0x810c2810a0 w 0x203000 

sudo rmmod sgx_yuv_gmsl2 >/dev/null 2>&1
sudo rmmod sgcam_gmsl2 >/dev/null 2>&1
sudo rmmod s56 >/dev/null 2>&1
sudo rmmod max96712 >/dev/null 2>&1
# sudo rmmod bmi088  >/dev/null 2>&1
# sudo rmmod kfifo_buf  >/dev/null 2>&1
sleep 2
sudo insmod ko/max96712.ko debug_on=1
#sudo insmod ko/max96712.ko

#GMSLMODE 0: GMSL1  1: GMSL2_6G  2:GMSL2_3G
sudo insmod ko/sgx-yuv-gmsl2.ko GMSLMODE_0=1,1,1,1 GMSLMODE_1=1,1,1,1

sudo insmod ko/pwm-gpio.ko >/dev/null 2>&1

chmod a+x boost_clock.sh
sudo ./boost_clock.sh
#for s56 imu
# sudo insmod ko/kfifo_buf.ko
# sudo insmod ko/bmi088.ko

## master: trig_mode=0, slave: trig_mode=2
#(For SG1S-OX01GC-G1G-Hxxx )sensor_mode=0:1280x960
#sensor_mode=1:1920x1080,sensor_mode=2:1920x1536,sensor_mode=3:1920x1537(1 line EMB),sensor_mode=4:2880x1860,sensor_mode=5:3840x2160
#sensor_mode=6:1600x1300 sensor_mode=7:3840x2160(For SG8-ISX028C-G2G-Hxxx)
v4l2-ctl -d /dev/video0 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video1 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video2 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video3 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video4 -c sensor_mode=7,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video5 -c sensor_mode=7,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video6 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0
v4l2-ctl -d /dev/video7 -c sensor_mode=1,trig_pin=0x00020000,trig_mode=0

green_print "Load modules done."
