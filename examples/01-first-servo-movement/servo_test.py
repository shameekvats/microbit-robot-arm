from microbit import sleep, i2c
from PCA9685 import PCA9685
from servo import Servos

# Initialize the PCA9685 using the default address (0x40)
pwm = PCA9685(i2c)

# Set frequency to 60Hz, good for servos
pwm.set_pwm_freq(60)

print('Moving servo on channel 4...')

# Create servo helper class
s1 = Servos(i2c)

# Move servo to different positions
print('Moving to 0 degrees')
s1.position(4, 0)   # Full left
sleep(1000)

print('Moving to 90 degrees')
s1.position(4, 90)  # Center
sleep(1000)

print('Moving to 180 degrees')
s1.position(4, 180) # Full right
sleep(1000)

print('Returning to center')
s1.position(4, 90)
sleep(1000)

print('Test complete!')
