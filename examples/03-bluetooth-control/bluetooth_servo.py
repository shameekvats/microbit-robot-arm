from microbit import sleep, i2c, display
from PCA9685 import PCA9685
from servo import Servos
import radio

# Initialize servo controller
pwm = PCA9685(i2c)
pwm.set_pwm_freq(60)
servos = Servos(i2c)

# Initialize Bluetooth radio
radio.on()
radio.config(channel=7, length=64)

# Servo channels
CHANNELS = {'base': 4, 'shoulder': 5, 'elbow': 6, 'gripper': 7}
positions = {'base': 90, 'shoulder': 90, 'elbow': 90, 'gripper': 90}

def init_servos():
    """Move all servos to center"""
    for channel in CHANNELS.values():
        servos.position(channel, 90)
    display.show('B')
    print('Bluetooth ready')

def parse_command(message):
    """Parse 'servo:angle' format"""
    try:
        parts = message.split(':')
        if len(parts) == 2:
            servo = parts[0].lower()
            angle = int(parts[1])
            if servo in CHANNELS and 0 <= angle <= 180:
                return servo, angle
    except:
        pass
    return None, None

def update_servo(servo_name, angle):
    """Update servo position"""
    channel = CHANNELS[servo_name]
    servos.position(channel, angle)
    positions[servo_name] = angle
    print(f'{servo_name}: {angle}°')

# Initialize
init_servos()

# Main loop
while True:
    message = radio.receive()
    if message:
        display.show('.')
        servo, angle = parse_command(message)
        if servo:
            update_servo(servo, angle)
            radio.send(f'OK:{servo}:{angle}')
        else:
            radio.send('ERROR')
        sleep(50)
        display.show('B')
    sleep(10)
