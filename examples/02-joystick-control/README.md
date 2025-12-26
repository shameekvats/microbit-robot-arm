# Joystick Control Example

## Overview

Control a servo motor using an analog joystick module. This example reads analog values from the joystick and maps them to servo angles for real-time control.

## Hardware Required

- BBC Micro:bit V2
- Keyestudio Servo Shield  
- 1× Joystick module
- 1× Servo motor
- DuPont wires (4-pin)
- Power supply

## Wiring

**Joystick to Servo Shield:**
```
Joystick → Shield Pin
GND → GND
+5V → V (5V)
VRx → P0 (X-axis)
VRy → P1 (Y-axis)
SW → P8 (Button)
```

**Servo to Channel 4:**
- Brown → G
- Red → V  
- Orange → S

## Code

```python
from microbit import sleep, i2c, pin0, pin1, pin8, display
from PCA9685 import PCA9685
from servo import Servos

# Initialize servo controller
pwm = PCA9685(i2c)
pwm.set_pwm_freq(60)
servos = Servos(i2c)

# Servo channel
SERVO_CHANNEL = 4

# Joystick deadzone (ignore small movements near center)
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
display.show('J')  # Show 'J' on LED matrix

while True:
    # Read joystick X-axis (0-1023)
    x_raw = pin0.read_analog()
    x_value = apply_deadzone(x_raw)
    
    # Map joystick (0-1023) to servo angle (0-180)
    servo_angle = map_value(x_value, 0, 1023, 0, 180)
    
    # Update servo position
    servos.position(SERVO_CHANNEL, servo_angle)
    
    # Optional: Read button
    button = pin8.read_digital()
    if button == 0:  # Button pressed
        print(f'Button pressed! Angle: {servo_angle}°')
        display.show('*')
        sleep(200)
        display.show('J')
    
    sleep(20)  # Small delay for smooth control
```

## How It Works

1. **Read Analog Input**: Joystick X-axis provides 0-1023 value
2. **Apply Deadzone**: Ignores small movements near center (reduces jitter)
3. **Map to Angle**: Converts 0-1023 range to 0-180° servo range
4. **Update Servo**: Sends new position to servo
5. **Loop**: Repeats ~50 times per second for smooth control

## Expected Behavior

- Move joystick left → Servo rotates to 0°
- Center joystick → Servo at 90°
- Move joystick right → Servo rotates to 180°
- Press button → Shows asterisk on LED display

## Troubleshooting

### Servo jitters even with deadzone
- Increase DEADZONE value (try 30 or 40)
- Improve power supply
- Add capacitor near joystick power pins

### Servo moves in wrong direction
Reverse the mapping:
```python
servo_angle = map_value(x_value, 0, 1023, 180, 0)  # Swapped 180 and 0
```

### Joystick doesn't center at 512
- Read and print x_raw value
- Use actual center value in apply_deadzone()

## Enhancements

### Control Multiple Servos
```python
x_value = pin0.read_analog()  # Left joystick X
y_value = pin1.read_analog()  # Left joystick Y

servo1_angle = map_value(x_value, 0, 1023, 0, 180)
servo2_angle = map_value(y_value, 0, 1023, 0, 180)

servos.position(4, servo1_angle)
servos.position(5, servo2_angle)
```

### Add Speed Control
```python
# Limit how fast servo can change
max_change = 5  # degrees per update
new_angle = map_value(x_value, 0, 1023, 0, 180)
if abs(new_angle - current_angle) > max_change:
    if new_angle > current_angle:
        current_angle += max_change
    else:
        current_angle -= max_change
else:
    current_angle = new_angle

servos.position(4, current_angle)
```

## Related Examples

- Example 1: First Servo Movement
- Example 3: Bluetooth Control
- Full project: `src/python/robot-arm/joystick_control.py`
