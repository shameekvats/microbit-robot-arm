from microbit import sleep, i2c
from PCA9685 import *
from servo import *

# Initialise the PCA9685 using the default address (0x40).
pwm = PCA9685.PCA9685(i2c)

# Set frequency to 60hz, good for servos.
pwm.set_pwm_freq(60)

print('Moving servo on channel 6, press Ctrl-C to quit...')

# Use servo 3 helper class to move channel 6 by degrees
s3 = Servos(i2c)

#Set the initial angle of servo 3(claw servo,channel 6)
s3.position(6, 180)
sleep(1000)

