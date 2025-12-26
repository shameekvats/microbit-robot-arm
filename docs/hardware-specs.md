# Hardware Specifications

## Keyestudio Robot Arm - Detailed Hardware Documentation

### System Overview

The Keyestudio Robot Arm is a 4-DOF (Degree of Freedom) educational robotics kit designed for BBC micro:bit. It combines mechanical design, servo control, and microcontroller programming to create a functional pick-and-place robot.

---

## Main Controller

### BBC Micro:bit V2

| Specification | Details |
|--------------|---------|
| Processor | Nordic nRF52833 (64 MHz ARM Cortex-M4) |
| Flash Memory | 512 KB |
| RAM | 128 KB |
| Bluetooth | Bluetooth 5.0, BLE |
| GPIO Pins | 25 pins (edge connector) |
| LED Display | 5×5 LED matrix |
| Buttons | 2 programmable + 1 reset |
| Sensors | Accelerometer, compass, microphone, light sensor, touch logo |
| Operating Voltage | 3.3V (via USB or battery) |
| Power Supply | Micro USB or 3V battery pack |

**Compatible with**: Micro:bit V1 (limited features) and V2 (full features)

---

## Servo Control Board

### Keyestudio 16-Channel Servo Shield

| Specification | Details |
|--------------|---------|
| Control Chip | PCA9685PW (I2C PWM driver) |
| Communication | I2C (address: 0x40) |
| PWM Channels | 16 independent channels |
| PWM Resolution | 12-bit (4096 levels) |
| PWM Frequency | 40-1000 Hz (configurable) |
| Recommended Frequency | 60 Hz for servos |
| Operating Voltage | 3.3V (logic), 5V (servo power) |
| Power Input | Micro USB: 5V DC<br>Terminal: 4.5-28V DC |
| Max Output Current | 1.5A per channel |
| Total Power | 32W maximum |
| Dimensions | 63mm × 43mm × 12mm |
| Weight | 18.6g |
| Mounting | Compatible with micro:bit edge connector |

#### Power Supply Notes

- **Micro USB Power**: Suitable for 1-4 servos (max 2A total)
- **External Power (Terminal)**: Required for 5+ servos or heavy loads
- **Voltage Range**: 4.5V-28V input, regulated to 5V for servos
- **Current Protection**: Built-in for over-current scenarios

#### I2C Communication

- **SDA**: Pin 20 (micro:bit)
- **SCL**: Pin 19 (micro:bit)
- **Address**: 0x40 (default, configurable)
- **Speed**: 400 kHz (Fast Mode)

---

## Servo Motors

### Standard 180° Servo (SG90 Type) - Quantity: 3

| Specification | Value |
|--------------|-------|
| Operating Voltage | 4.8V - 6V |
| Stall Torque | 1.8 kg·cm @ 4.8V |
| Speed | 0.1 sec/60° @ 4.8V |
| Rotation Range | 180° (±90° from center) |
| PWM Pulse Width | 500-2500 µs (1-2 ms typical) |
| Neutral Position | 1500 µs |
| Gear Material | Plastic |
| Weight | ~9g |
| Dimensions | 23 × 12.2 × 29 mm |

**Used For**: Shoulder, elbow, gripper joints (lighter loads)

### Metal Gear 180° Servo (MG90S Type) - Quantity: 1

| Specification | Value |
|--------------|-------|
| Operating Voltage | 4.8V - 6V |
| Stall Torque | 2.2 kg·cm @ 4.8V<br>2.5 kg·cm @ 6V |
| Speed | 0.1 sec/60° @ 4.8V |
| Rotation Range | 180° (±90° from center) |
| PWM Pulse Width | 500-2500 µs |
| Neutral Position | 1500 µs |
| Gear Material | Metal |
| Weight | ~13.4g |
| Dimensions | 23 × 12.2 × 29 mm |

**Used For**: Base rotation (high torque requirement)

### Servo Channel Mapping

| Servo | Channel | Function | Joystick Control |
|-------|---------|----------|------------------|
| Servo 1 | 4 | Base Rotation | Left JS X-axis |
| Servo 2 | 5 | Shoulder | Left JS Y-axis |
| Servo 3 | 6 | Elbow | Right JS Y-axis |
| Servo 4 | 7 | Gripper | Right JS Button |

---

## Input Devices

### Keyestudio Joystick Module - Quantity: 2

| Specification | Details |
|--------------|---------|
| Operating Voltage | 3.3V - 5V |
| Output Type | Analog (0-1023 range on micro:bit) |
| X-Axis Output | Analog voltage (VRx pin) |
| Y-Axis Output | Analog voltage (VRy pin) |
| Button | Digital (Z pin, active LOW) |
| Resting Position | ~512 (center) |
| Range | 0 (full left/down) to 1023 (full right/up) |
| Deadzone | ±10-20 units from center |
| Interface | 5-pin header (GND, +5V, VRx, VRy, SW) |

#### Pin Connections

**Left Joystick** (Base & Shoulder):
- VRx → Pin 0
- VRy → Pin 1
- SW → Pin 8

**Right Joystick** (Elbow & Gripper):
- VRx → Pin 2
- VRy → Pin 3
- SW → Pin 12

---

## Mechanical Structure

### Acrylic Components

| Component | Quantity | Material | Purpose |
|-----------|----------|----------|---------|
| Base Plate | 1 | 3mm Acrylic | Mounting platform |
| Arm Segments | 2 | 3mm Acrylic | Upper/lower arm |
| Gripper Parts | 2 | 3mm Acrylic | Claw mechanism |
| Servo Mounts | 4 | 3mm Acrylic | Servo holders |

### Fasteners & Hardware

| Item | Quantity | Specification |
|------|----------|---------------|
| M3×6mm Round Head Screws | 12 | Servo mounting |
| M3×10mm Round Head Screws | 22 | General assembly |
| M3×12mm Round Head Screws | 12 | Arm joints |
| M3×14mm Flat Head Screws | 2 | Base mounting |
| M3×16mm Flat Head Screws | 2 | Special joints |
| M3×24+6mm Copper Pillars | 4 | Board standoffs |
| M3×6+6mm Copper Pillars | 10 | Spacers |
| M3 Hex Nuts | 22 | Standard nuts |
| M3 Self-Locking Nuts | 24 | Anti-vibration |
| M2×5mm Self-Tapping Screws | 10 | Servo horns |
| M2×8mm Self-Tapping Screws | 2 | Small components |
| M3 Washers | 10 | Load distribution |

### Physical Specifications

| Measurement | Value |
|-------------|-------|
| Height (Extended) | ~250mm |
| Base Diameter | ~120mm |
| Reach (Horizontal) | ~200mm |
| Gripper Opening | 0-50mm |
| Total Weight | ~350g |
| Payload Capacity | 50-100g (depending on position) |

---

## Power System

### Battery Pack

| Specification | Details |
|--------------|---------|
| Type | 6×AA Battery Holder |
| Voltage Output | 9V nominal (6×1.5V) |
| Voltage Range | 7.2V-9V (rechargeable/alkaline) |
| Connection | Terminal block on servo shield |
| Polarity | Red (+), Black (−) |
| Capacity | Depends on batteries (~2000-3000 mAh typical) |
| Runtime | 1-3 hours (depending on servo usage) |

### Power Budget

| Component | Current Draw |
|-----------|--------------|
| Micro:bit | 100 mA (active), 18 mA (sleep) |
| PCA9685 Board | 10 mA |
| SG90 Servo (idle) | 10 mA each |
| SG90 Servo (moving) | 100-220 mA each |
| MG90S Servo (moving) | 150-300 mA |
| Joystick Module | 15 mA each |

**Maximum Current**: ~1.2A (all servos active)

---

## Communication Protocols

### I2C (Inter-Integrated Circuit)

- **Purpose**: Micro:bit ↔ PCA9685 communication
- **Pins**: SDA (Pin 20), SCL (Pin 19)
- **Speed**: 400 kHz
- **Address**: 0x40

### Bluetooth Low Energy

- **Version**: Bluetooth 5.0 (V2), 4.0 (V1)
- **Range**: 30-50m (open area)
- **Services**: UART, LED, Button, IO Pin
- **Power**: Low energy consumption
- **Pairing**: Required for secure connection

### Serial/UART

- **Baud Rate**: 115200 (default)
- **Purpose**: Debugging, data logging
- **Interface**: USB or TX/RX pins

---

## Environmental Specifications

| Parameter | Specification |
|-----------|---------------|
| Operating Temperature | 0°C to 40°C |
| Storage Temperature | -10°C to 50°C |
| Humidity | 20% to 80% (non-condensing) |
| Indoor Use | Recommended |

---

## Safety & Compliance

- **Voltage**: Low voltage (≤12V recommended)
- **RoHS Compliant**: Yes
- **CE Marking**: Educational product
- **Age Recommendation**: 12+ years (with supervision)

---

## Compatibility

### Supported Programming Environments

- MakeCode (Block-based & JavaScript)
- MicroPython
- Scratch (via extensions)

### Operating Systems

- Windows 7/8/10/11
- macOS 10.11+
- Linux (Ubuntu, Raspberry Pi OS)
- Chrome OS (web-based)

### Mobile Apps

- Android 5.0+
- iOS 10+

---

## Expansion Capabilities

The servo shield provides expansion pins for additional sensors and modules:

| Pin | Available | Type |
|-----|-----------|------|
| P0-P2 | Yes | Analog/Digital |
| P8, P12-P16 | Yes | Digital |
| 3.3V | Multiple | Power output |
| GND | Multiple | Ground |

**Expandable With**:
- Ultrasonic sensors
- LED strips
- Additional buttons
- Temperature sensors
- IR receivers

---

## Comparison: KS4038 vs KS4039

| Feature | KS4038 | KS4039 |
|---------|--------|--------|
| Micro:bit Included | ✅ Yes (V2) | ❌ No (BYO) |
| Servo Shield | ✅ Included | ✅ Included |
| Mechanical Parts | ✅ Included | ✅ Included |
| Documentation | ✅ Included | ✅ Included |
| Price Difference | Higher | Lower |

---

## Additional Resources

- [PCA9685 Datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf)
- [BBC Micro:bit Hardware](https://tech.microbit.org/hardware/)
- [Servo Motor Tutorial](https://learn.adafruit.com/adafruit-16-channel-pwm-servo-hat-for-raspberry-pi)

---

**Document Version**: 1.0  
**Last Updated**: December 26, 2025  
**Author**: Shameek Vats
