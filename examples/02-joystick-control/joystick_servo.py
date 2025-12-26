from microbit import sleep, i2c, pin0, pin1, pin8, display
from PCA9685 import PCA9685
from servo import Servos

# Initialize servo controller
pwm = PCA9685(i2c)
pwm.set_pwm_freq(60)
servos = Servos(i2c)

# Servo channel
SERVO_CHANNEL = 4

# Joystick deadzone
DEADZONE = 20

def map_value(value, in_min, in_max, out_min, out_max):
    """Map value from one range to another"""
    return (value - in_min) * (out_max - out_min) // (in_max - in_min) + out_min

def apply_deadzone(value, center=512, zone=DEADZONE):
    """Return center if within deadzone"""
    if abs(value - center) < zone:
        return center
    return value

print('Joystick control starting...')
display.show('J')

while True:
    # Read joystick X-axis
    x_raw = pin0.read_analog()
    x_value = apply_deadzone(x_raw)
    
    # Map to servo angle
    servo_angle = map_value(x_value, 0, 1023, 0, 180)
    
    # Update servo
    servos.position(SERVO_CHANNEL, servo_angle)
    
    # Check button
    button = pin8.read_digital()
    if button == 0:
        print(f'Button! Angle: {servo_angle}°')
        display.show('*')
        sleep(200)
        display.show('J')
    
    sleep(20)
