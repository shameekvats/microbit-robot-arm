# First Servo Movement

## Overview

This example demonstrates the basic operation of a single servo motor using the PCA9685 PWM controller. It's the simplest starting point for testing your robot arm assembly.

## What You'll Learn

- Initialize the PCA9685 servo controller via I2C
- Set PWM frequency for servo control (60Hz)
- Move a servo to specific angles (0°, 90°, 180°)
- Basic servo positioning commands

## Hardware Required

- BBC Micro:bit V2
- Keyestudio Servo Shield
- 1× Servo motor (any of the 4 servos)
- Power supply (USB or battery)

## Wiring

Connect one servo to Channel 4 (S4) on the servo shield:
- Brown wire → G (Ground)
- Red wire → V (5V Power)
- Orange wire → S (Signal)

## Code

```python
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
```

## How It Works

1. **Import Libraries**: Brings in micro:bit I2C and servo control libraries
2. **Initialize PCA9685**: Creates PWM controller object at I2C address 0x40
3. **Set Frequency**: Configures 60Hz PWM (standard for hobby servos)
4. **Create Servo Object**: Helper class simplifies angle-based control
5. **Position Command**: `s1.position(channel, angle)` moves servo to specified angle

## Expected Behavior

The servo should:
1. Move to 0° (fully to one side)
2. Wait 1 second
3. Move to 90° (center position)
4. Wait 1 second
5. Move to 180° (fully to other side)
6. Wait 1 second
7. Return to 90° (center)

## Troubleshooting

### Servo doesn't move
- Check power supply (needs 5V, 1A+)
- Verify wire connections (G-V-S order)
- Ensure libraries are uploaded to micro:bit
- Check channel number (should be 4 for this example)

### Servo jitters
- Improve power supply (use battery, not just USB)
- Check for loose connections
- Verify code is running (check REPL output)

### Wrong range of motion
- Some servos have slightly different ranges
- Try adjusting min/max values in servo.py library
- Check servo is not mechanically blocked

## Next Steps

Once this works:
1. Try different channels (5, 6, 7)
2. Experiment with different angles
3. Add smooth movement (small angle increments)
4. Control multiple servos simultaneously

## Files Needed

Upload these to your micro:bit:
- `PCA9685.py` (from `src/python/libraries/`)
- `servo.py` (from `src/python/libraries/`)
- This script as `main.py`

## Related Examples

- Example 2: Joystick Control
- Calibration scripts in `src/python/robot-arm/calibration/`
