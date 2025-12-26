# Servo Shield Connection Guide

## Keyestudio 16-Channel Servo Shield - Pin Mapping & Connections

### Overview

The Keyestudio Servo Shield uses the PCA9685PW chip to provide 16 PWM channels for servo control, communicating with the micro:bit via I2C protocol.

---

## I2C Connection

### Micro:bit to PCA9685

| Micro:bit Pin | Function | PCA9685 Pin | Notes |
|---------------|----------|-------------|-------|
| Pin 19 | SCL (Clock) | SCL | I2C clock signal |
| Pin 20 | SDA (Data) | SDA | I2C data signal |
| 3.3V | Logic Power | VCC | Powers PCA9685 logic |
| GND | Ground | GND | Common ground |

**I2C Address**: 0x40 (64 in decimal)  
**Bus Speed**: 400 kHz (Fast Mode)

---

## Servo Channel Mapping

### Standard Configuration for Robot Arm

| Channel | Servo Type | Function | Physical Location | Joystick Control |
|---------|------------|----------|-------------------|------------------|
| **S4** (Pin 4) | MG90S (metal) | Base Rotation | Bottom/Base | Left JS - X-axis |
| **S5** (Pin 5) | SG90 | Shoulder | Lower joint | Left JS - Y-axis |
| **S6** (Pin 6) | SG90 | Elbow | Middle joint | Right JS - Y-axis |
| **S7** (Pin 7) | SG90 | Gripper | End effector | Right JS - Button |

### Available Expansion Channels

Channels S0-S3 and S8-S15 are available for additional servos or devices.

---

## Servo Pin Layout (Per Channel)

Each servo channel has 3 pins:

```
[G] [V] [S]
```

| Pin | Name | Function | Color (Standard) |
|-----|------|----------|------------------|
| G | Ground | 0V reference | Brown/Black |
| V | Power | 5V power | Red |
| S | Signal | PWM control | Orange/Yellow/White |

⚠️ **CRITICAL**: Match wire colors to pin order! Reversed connections can damage servos.

---

## GPIO Pin Assignments

### Pins Used for Joystick Input

| Micro:bit Pin | Function | Connected To | Signal Type |
|---------------|----------|--------------|-------------|
| **P0** | Analog Input | Left Joystick VRx | 0-1023 |
| **P1** | Analog Input | Left Joystick VRy | 0-1023 |
| **P2** | Analog Input | Right Joystick VRx | 0-1023 |
| **P3** | Analog Input | Right Joystick VRy | 0-1023 |
| **P8** | Digital Input | Left Joystick SW | LOW when pressed |
| **P12** | Digital Input | Right Joystick SW | LOW when pressed |

### Available GPIO Pins

These pins are brought out on the servo shield and available for expansion:

| Pin Group | Pins | Type | Notes |
|-----------|------|------|-------|
| Analog/Digital | P0, P1, P2 | Both | Used by joysticks |
| Digital Only | P8, P12, P13, P14, P15, P16 | Digital | P8, P12 used for buttons |
| I2C (Reserved) | P19, P20 | I2C | Used by PCA9685 |

---

## Power Connections

### Option 1: USB Power (Micro USB Port)

```
[USB Port] → [5V Regulator] → [Servo Power Rails]
                              → [PCA9685 Logic]
                              → [Micro:bit]
```

- **Voltage**: 5V DC
- **Current Limit**: 2A maximum
- **Suitable For**: 
  - Programming and testing
  - 1-2 servos light operation
  - Development work

⚠️ **Not suitable** for driving multiple servos under load

### Option 2: External Power (Terminal Block)

```
[Battery/PSU] → [Terminal Block] → [Voltage Regulator] → [Servo Rails]
  (4.5-28V)       (+ / -)            (5V output)          (All 16 channels)
```

- **Input Voltage Range**: 4.5V - 28V DC
- **Recommended**: 6-12V (6×AA = 9V nominal)
- **Terminal Type**: Screw terminals (green)
- **Polarity**: Red (+) / Black (−)
- **Max Current**: 1.5A per channel, 32W total

⚠️ **Always check polarity** before connecting power!

### Dual Power Configuration (Recommended)

For best results, use both:
- **USB**: Powers micro:bit logic (stable 5V)
- **Battery**: Powers servos (high current capacity)

This prevents servo current draw from affecting micro:bit stability.

---

## Joystick Module Connections

### Left Joystick (Base & Shoulder Control)

```
Joystick Pin → Servo Shield Pin
---------------------------------
GND          → GND
+5V          → V (5V)
VRx          → P0 (Analog)
VRy          → P1 (Analog)
SW           → P8 (Digital)
```

### Right Joystick (Elbow & Gripper Control)

```
Joystick Pin → Servo Shield Pin
---------------------------------
GND          → GND
+5V          → V (5V)
VRx          → P2 (Analog)
VRy          → P3 (Analog)
SW           → P12 (Digital)
```

### Joystick Pinout Diagram

```
Joystick Module (Top View)
┌─────────────────┐
│   [Joystick]    │
│                 │
│  GND  +5V  VRx  │
│  VRy   SW       │
└─────────────────┘
```

---

## Complete Wiring Diagram

```
┌───────────────────────────────────────────────────┐
│         BBC MICRO:BIT V2                          │
│    [LED Matrix]  [Buttons A B]  [Logo]           │
└────────────┬──────────────────────────────────────┘
             │ (Edge Connector)
             ↓
┌────────────────────────────────────────────────────┐
│    KEYESTUDIO 16-CHANNEL SERVO SHIELD              │
│    ┌──────────────────────────────────────┐       │
│    │         PCA9685 Chip                 │       │
│    │    I2C Address: 0x40                 │       │
│    └──────────────────────────────────────┘       │
│                                                     │
│  Servo Channels:                                   │
│  [S0] [S1] [S2] [S3] [S4] [S5] [S6] [S7]         │
│  [S8] [S9] [S10][S11][S12][S13][S14][S15]        │
│                      ↓    ↓    ↓    ↓             │
│                    Base Shld Elbo Grip            │
│                                                     │
│  GPIO Expansion:                                   │
│  [P0] [P1] [P2] [P3] ... [P8] ... [P12]          │
│   ↓    ↓    ↓    ↓           ↓          ↓        │
│  L-X  L-Y  R-X  R-Y        L-Btn     R-Btn       │
│                                                     │
│  Power:                                            │
│  [USB Port] or [Terminal: + -]                    │
└────────────────────────────────────────────────────┘
         ↓                    ↓
    [Servos × 4]        [Joysticks × 2]
```

---

## PWM Configuration

### Servo Control Timing

| Parameter | Value | Notes |
|-----------|-------|-------|
| PWM Frequency | 60 Hz | Standard for hobby servos |
| Pulse Width Range | 500-2500 µs | Full rotation range |
| Neutral Position | 1500 µs | 90° center position |
| Minimum (0°) | 500-1000 µs | Adjust per servo |
| Maximum (180°) | 2000-2500 µs | Adjust per servo |

### PCA9685 Resolution

- **PWM Resolution**: 12-bit (4096 steps)
- **Frequency Range**: 40-1000 Hz
- **Per-Channel Control**: Independent timing

---

## Code Reference

### Initialize I2C and PCA9685

```python
from microbit import i2c
from PCA9685 import PCA9685
from servo import Servos

# Initialize PCA9685
pwm = PCA9685(i2c)
pwm.set_pwm_freq(60)  # 60Hz for servos

# Create servo controller
servos = Servos(i2c)
```

### Control Individual Servo

```python
# Set servo on channel 4 to 90 degrees
servos.position(4, 90)

# Valid range: 0-180 degrees
# Channels: 0-15
```

### Read Joystick Input

```python
from microbit import pin0, pin1, pin8

# Read analog values (0-1023)
x_axis = pin0.read_analog()
y_axis = pin1.read_analog()

# Read button (0=pressed, 1=released)
button = pin8.read_digital()
```

---

## Troubleshooting Connections

### I2C Communication Test

```python
# Check if PCA9685 is detected
devices = i2c.scan()
print(devices)  # Should show [64] (0x40)
```

**If empty**: Check micro:bit is fully seated in shield

### Servo Not Responding

1. Check channel number (4-7 for robot arm)
2. Verify power supply (need >7V, >1A)
3. Check wire order: G-V-S
4. Test with another channel

### Joystick Not Working

1. Verify pin connections (P0-P3)
2. Check 5V and GND connected
3. Test analog reading in REPL
4. Inspect for loose wires

---

## Safety Notes

⚠️ **Important Safety Guidelines**:

1. **Power Off First**: Always disconnect power before changing connections
2. **Check Polarity**: Double-check + and − on terminal blocks
3. **Voltage Limits**: Don't exceed 28V input
4. **Current Limits**: Use appropriate power supply (2A+ recommended)
5. **Wire Gauge**: Use adequate wire thickness for current
6. **Secure Connections**: Tighten all screw terminals
7. **Inspect Regularly**: Check for loose wires, especially at joints

---

## Expansion Ideas

The shield has capacity for additional components:

- **More Servos**: Channels 0-3, 8-15 available
- **LED Strips**: PWM channels can drive LEDs
- **Sensors**: Use available GPIO pins
- **Additional Buttons**: P13-P16 available
- **Ultrasonic Sensor**: For distance measurement
- **Buzzer**: For audio feedback

---

**Document Version**: 1.0  
**Last Updated**: December 26, 2025  
**Author**: Shameek Vats
