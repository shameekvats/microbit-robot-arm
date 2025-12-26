from microbit import sleep, i2c
from PCA9685 import *
from servo import *

# Initialise the PCA9685 using the default address (0x40).
pwm = PCA9685.PCA9685(i2c)

# Set frequency to 60hz, good for servos.
pwm.set_pwm_freq(60)

print('Moving servo on channel 4, press Ctrl-C to quit...')

# Use servo 1 helper class to move channel 4 by degrees
s1 = Servos(i2c)

#Set the initial angle of servo 1(right servo,channel 4)
s1.position(4, 0)
sleep(1000)

