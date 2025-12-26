# Bluetooth Control Example

## Overview

Control the robot arm wirelessly using Bluetooth from a mobile device. This example sets up Bluetooth communication and receives commands to control servo positions.

## Hardware Required

- BBC Micro:bit V2 (Bluetooth 5.0 required)
- Keyestudio Servo Shield
- 4× Servo motors (robot arm)
- Mobile device (Android/iOS)
- Power supply (battery recommended for wireless operation)

## Software Required

- Keyestudio Robot Arm app (see `apps/` folder)
- OR BBC micro:bit app with custom pairing

## Wiring

Connect all servos to their designated channels:
- Base (MG90S) → Channel 4
- Shoulder → Channel 5
- Elbow → Channel 6
- Gripper → Channel 7

## Code

```python
from microbit import sleep, i2c, uart, display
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
CHANNELS = {
    'base': 4,
    'shoulder': 5,
    'elbow': 6,
    'gripper': 7
}

# Current positions (start at center)
positions = {
    'base': 90,
    'shoulder': 90,
    'elbow': 90,
    'gripper': 90
}

def init_servos():
    """Move all servos to center position"""
    for servo, channel in CHANNELS.items():
        servos.position(channel, 90)
    display.show('B')  # Show 'B' for Bluetooth
    print('Bluetooth control ready')

def parse_command(message):
    """Parse incoming Bluetooth command
    Format: 'servo:angle' e.g., 'base:45' or 'shoulder:120'
    """
    try:
        parts = message.split(':')
        if len(parts) == 2:
            servo_name = parts[0].lower()
            angle = int(parts[1])
            
            # Validate
            if servo_name in CHANNELS and 0 <= angle <= 180:
                return servo_name, angle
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

# Main control loop
while True:
    # Check for Bluetooth message
    message = radio.receive()
    
    if message:
        display.show('.')  # Blink to show message received
        
        # Parse and execute command
        servo_name, angle = parse_command(message)
        if servo_name:
            update_servo(servo_name, angle)
            # Send acknowledgment
            radio.send(f'OK:{servo_name}:{angle}')
        else:
            radio.send('ERROR')
        
        sleep(50)
        display.show('B')
    
    sleep(10)
```

## Command Protocol

Send commands via Bluetooth in this format:

```
servo_name:angle
```

### Examples:
- `base:0` - Move base to 0°
- `shoulder:90` - Move shoulder to 90°
- `elbow:135` - Move elbow to 135°
- `gripper:180` - Open gripper fully

### Responses:
- `OK:servo:angle` - Command executed successfully
- `ERROR` - Invalid command format

## Pairing Process

### First Time Setup:

1. **Flash this code** to micro:bit
2. **Press A+B** on micro:bit when "B" shows
3. **Open mobile app** (Keyestudio or micro:bit app)
4. **Scan for devices** - look for "BBC micro:bit [xxxxx]"
5. **Pair** - may need to enter pairing code shown on LED display
6. **Connect** - "B" should appear steady when connected

### Using Official App:

The Keyestudio Robot Arm app provides:
- Virtual joystick interface
- Individual servo sliders
- Preset positions
- Save/load sequences

## Expected Behavior

- LED shows "B" when ready
- LED blinks briefly when command received
- Servos move to commanded positions
- Acknowledgments sent back to phone

## Troubleshooting

### Can't find micro:bit in app
- Ensure Bluetooth is enabled on phone
- Press A+B to enter pairing mode
- Micro:bit must be powered on
- Try moving closer (within 3-5m initially)

### Commands not working
- Check command format: `servo:angle`
- Valid servos: base, shoulder, elbow, gripper
- Angles: 0-180 only
- Check radio channel matches app (channel 7)

### Intermittent connection
- Improve power supply (use battery, not USB through computer)
- Reduce distance between devices
- Remove obstacles
- Check battery level

### Servos move erratically
- Power supply insufficient
- Bluetooth interference
- Add delays between movements
- Check for loose connections

## Alternative: UART Bluetooth

For more advanced control, use UART over Bluetooth:

```python
uart.init(baudrate=115200)

while True:
    if uart.any():
        data = uart.read()
        # Process UART data
```

## Security Notes

- Bluetooth range: ~30-50m open area
- Pairing required for security
- Reset micro:bit to unpair
- Use unique channel number for multiple robots

## Enhancements

### Add Position Memory
```python
# Save current position
if message == 'save':
    saved_position = positions.copy()
    radio.send('SAVED')

# Recall saved position
if message == 'recall':
    for servo, angle in saved_position.items():
        update_servo(servo, angle)
        sleep(100)
```

### Add Smooth Movement
```python
def smooth_move(servo_name, target_angle, steps=20):
    """Move servo smoothly in steps"""
    current = positions[servo_name]
    step_size = (target_angle - current) / steps
    
    for i in range(steps):
        new_angle = int(current + step_size * (i + 1))
        update_servo(servo_name, new_angle)
        sleep(50)
```

## Mobile App Info

See `apps/` folder for:
- Android APK download
- iOS App Store link
- App user manual
- Custom app development guide

## Related Examples

- Example 2: Joystick Control (for local control)
- Full project: `src/python/robot-arm/bluetooth_control.py`

## Range Test

To test Bluetooth range:
1. Flash code to micro:bit
2. Power with battery
3. Open app and connect
4. Slowly walk away while sending commands
5. Note maximum functional distance
