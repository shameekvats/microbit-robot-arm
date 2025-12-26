# Python Libraries

## Required Libraries for Micro:bit Robot Arm

These libraries must be copied to your micro:bit before running the robot arm programs.

---

## 📦 Library Files

### PCA9685.py
**Purpose**: Driver for PCA9685 16-channel PWM controller  
**Author**: Adafruit Industries (Brian Norman)  
**License**: MIT  
**Size**: ~5KB

Controls the servo shield's PWM chip via I2C communication.

**Key Functions**:
- `set_pwm_freq(freq)` - Set PWM frequency (60Hz for servos)
- `set_pwm(channel, on, off)` - Set channel PWM values
- `duty(index, value)` - Set duty cycle

### servo.py
**Purpose**: High-level servo control interface  
**Author**: Adafruit Industries (Brian Norman)  
**License**: MIT  
**Size**: ~2KB

Simplifies servo positioning with angle-based control.

**Key Functions**:
- `position(index, degrees)` - Set servo angle (0-180°)
- `release(index)` - Turn off servo signal

---

## 📥 Installation Methods

### Method 1: Using Mu Editor (Recommended for Beginners)

1. **Open Mu Editor**
2. **Click "Files"** button (bottom toolbar)
3. **Drag and drop** `PCA9685.py` and `servo.py` from left panel to right panel (micro:bit)
4. **Wait** for transfer to complete
5. **Close Files** view

### Method 2: Using uflash/microfs (Command Line)

```bash
# Install microfs if not already installed
pip install microfs

# Copy libraries to micro:bit
ufs put PCA9685.py
ufs put servo.py

# Verify files are on micro:bit
ufs ls
```

### Method 3: Using Python microbit Module

```python
import microfs

# Copy file
with open('PCA9685.py', 'rb') as f:
    microfs.put('PCA9685.py', f.read())

with open('servo.py', 'rb') as f:
    microfs.put('servo.py', f.read())
```

---

## 🔧 Usage in Your Code

```python
# Import the libraries
from microbit import i2c
from PCA9685 import PCA9685
from servo import Servos

# Initialize PCA9685
pwm = PCA9685(i2c)
pwm.set_pwm_freq(60)  # 60Hz for servos

# Create servo controller
servos = Servos(i2c)

# Move servo on channel 4 to 90 degrees
servos.position(4, 90)
```

---

## 📚 Library Documentation

### PCA9685 Class

```python
class PCA9685(object):
    def __init__(self, i2c, address=0x40)
    def set_pwm_freq(self, freq_hz)
    def set_pwm(self, channel, on, off)
    def set_all_pwm(self, on, off)
    def duty(self, index, value=None, invert=False)
```

### Servos Class

```python
class Servos:
    def __init__(self, i2c, address=0x40, freq=50, 
                 min_us=600, max_us=2400, degrees=180)
    def position(self, index, degrees=None, radians=None, 
                 us=None, duty=None)
    def release(self, index)
```

---

## 🎛️ Customization

### Adjust Servo Range

If your servos have different pulse width requirements:

```python
# Edit servo.py or pass parameters
servos = Servos(i2c, min_us=500, max_us=2500)
```

### Change I2C Address

If using multiple PCA9685 boards:

```python
# Board 1 at 0x40 (default)
pwm1 = PCA9685(i2c, address=0x40)

# Board 2 at 0x41 (solder jumper)
pwm2 = PCA9685(i2c, address=0x41)
```

---

## ⚠️ Common Issues

### Import Error

**Problem**: `ImportError: no module named 'PCA9685'`

**Solutions**:
1. Verify files are on micro:bit (use Mu "Files" view)
2. Check file names are exact (case-sensitive)
3. Ensure files are in root directory, not subfolder
4. Re-upload files

### Memory Error

**Problem**: `MemoryError: memory allocation failed`

**Solutions**:
1. Delete unused files from micro:bit
2. Minimize comments in your code
3. Use shorter variable names
4. Simplify code logic

### I2C Error

**Problem**: `OSError: [Errno 5] EIO`

**Solutions**:
1. Check micro:bit is properly seated in servo shield
2. Verify I2C connections (pins 19, 20)
3. Check power supply
4. Try power cycling

---

## 📊 File Sizes

| File | Size | Memory Impact |
|------|------|---------------|
| PCA9685.py | ~5KB | Low |
| servo.py | ~2KB | Low |
| **Total** | **~7KB** | **Leaves plenty of room for your code** |

Micro:bit V2 has 512KB flash and 128KB RAM - these libraries are very efficient!

---

## 🔍 Source Code

The complete source code for these libraries is available in this folder:
- [PCA9685.py](PCA9685.py)
- [servo.py](servo.py)

Original source:
- Based on Adafruit CircuitPython libraries
- Adapted for micro:bit MicroPython
- Included with Keyestudio kit

---

## 🙏 Credits

- **Original Authors**: Adafruit Industries, Brian Norman
- **License**: MIT License
- **Adapted By**: Keyestudio Technology
- **MicroPython Port**: micro:bit community

---

## 📝 License

These libraries are provided under the MIT License:

```
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

See file headers for full license text.

---

## 🔗 Additional Resources

- [Adafruit PCA9685 Guide](https://learn.adafruit.com/16-channel-pwm-servo-driver)
- [MicroPython I2C Docs](https://microbit-micropython.readthedocs.io/en/v2-docs/i2c.html)
- [PCA9685 Datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf)

---

**Last Updated**: December 26, 2025  
**Maintained By**: Shameek Vats
