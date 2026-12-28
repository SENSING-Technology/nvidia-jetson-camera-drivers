#!/bin/bash

PWMCHIP=/sys/class/pwm/pwmchip5
PWMNUM=0
PWMPATH=$PWMCHIP/pwm$PWMNUM

if [ -d "$PWMPATH" ]; then
    echo 0 > $PWMPATH/enable          
    echo $PWMNUM > $PWMCHIP/unexport  
fi

echo $PWMNUM > $PWMCHIP/export

# # set up parameters
echo 16666666 > $PWMPATH/period      # 60 Hz 
echo 1666666 > $PWMPATH/duty_cycle  

#echo 25000000 > $PWMPATH/period      # 40 Hz 
#echo 2500000 > $PWMPATH/duty_cycle  

#echo 40000000 > $PWMPATH/period      # 25 Hz 
#echo 4000000 > $PWMPATH/duty_cycle  

#echo 55555555 > $PWMPATH/period      # 18 Hz 
#echo 5555555 > $PWMPATH/duty_cycle 

#echo 33333333 > $PWMPATH/period      # 30 Hz 
#echo 3300000 > $PWMPATH/duty_cycle  




echo 1 > $PWMPATH/enable
