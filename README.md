# 🤖 Micro:bit Robot Arm Project

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Micro:bit](https://img.shields.io/badge/micro:bit-V2-red.svg)
![Python](https://img.shields.io/badge/python-MicroPython-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

A fully functional 4-DOF (Degree of Freedom) robotic arm controlled by BBC micro:bit, featuring joystick control, Bluetooth connectivity, and mobile app integration.

<!-- ![Robot Arm](docs/images/robot-arm-placeholder.jpg) -->
<!-- Photo will be added after assembly -->

## 🎯 Project Overview

This project showcases my hands-on experience with micro:bit programming and robotics. I assembled and programmed a complete robot arm kit from Keyestudio, implementing both MicroPython and MakeCode solutions for servo control, sensor integration, and wireless communication.

### Key Achievements

- ✅ Successfully assembled 4-DOF robot arm with 29+ mechanical components
- ✅ Implemented dual joystick control system with analog input processing
- ✅ Developed Bluetooth remote control functionality for mobile devices
- ✅ Created calibration scripts for precise servo positioning (0°, 90°, 180°)
- ✅ Built multiple control modes (manual, programmed sequences, remote)
- ✅ Integrated PCA9685 PWM driver for 16-channel servo control via I2C

## 🛠️ Hardware Components

### Main Components

| Component | Quantity | Description |
|-----------|----------|-------------|
| BBC Micro:bit V2 | 1 | Main microcontroller with Bluetooth |
| Keyestudio 16-channel Servo Shield | 1 | PCA9685-based PWM driver |
| 180° Servo (Standard) | 3 | Arm joint motors |
| 180° Servo (Metal Gear) | 1 | High-torque base motor |
| Joystick Module | 2 | Dual-axis analog control |
| Acrylic Arm Structure | 1 set | Mechanical frame components |
| Battery Holder (6xAA) | 1 | External power supply |

### Technical Specifications

- **Working Voltage**: DC 5V
- **Power Supply Options**: 
  - Micro USB: DC 5V (up to 2A)
  - Green Terminals: DC 4.5V-28V
- **Bluetooth Range**: 30-50m (open area)
- **PWM Channels**: 16 (I2C controlled)
- **Control Chip**: PCA9685PW
- **PWM Frequency**: 40-1000Hz (60Hz for servos)
- **Maximum Output Current**: 1.5A
- **Maximum Power**: 32W

## 🎓 Skills Demonstrated

### Programming & Software
- **MicroPython**: Embedded Python development for micro:bit
- **MakeCode**: Visual block-based programming
- **I2C Communication**: Hardware protocol implementation
- **PWM Control**: Pulse Width Modulation for servo positioning
- **Event-Driven Programming**: Button handlers and sensor callbacks

### Hardware & Electronics
- **Servo Motor Control**: Precise angle positioning and calibration
- **Sensor Integration**: Joystick analog input (ADC)
- **Power Management**: Multiple power sources and distribution
- **Circuit Assembly**: Wiring, connection management
- **Mechanical Assembly**: 29+ component robotic system

### Wireless & Communication
- **Bluetooth LE**: Low Energy wireless protocol
- **Mobile App Integration**: Android & iOS connectivity
- **Serial Communication**: Debugging and data transmission

### Problem Solving
- Servo calibration and offset correction
- Power supply troubleshooting
- Mechanical alignment and fine-tuning
- Code optimization for real-time control

## 🚀 Quick Start

### Prerequisites

- BBC micro:bit V2 (or V1 with some limitations)
- Micro USB cable
- 6x AA batteries (for external power)
- Computer with internet connection

### Software Setup

1. **MicroPython Option**:
   ```bash
   # Install Mu Editor or use https://python.microbit.org/v/3
   # Upload libraries: PCA9685.py, servo.py
   # Flash your main program
   ```

2. **MakeCode Option**:
   - Visit [makecode.microbit.org](https://makecode.microbit.org/)
   - Import .hex files from `src/makecode/`
   - Flash to micro:bit

### Hardware Setup

1. Connect micro:bit to the Keyestudio Servo Shield
2. Connect 4 servos to channels 4, 5, 6, and 7
3. Connect joystick modules to available GPIO pins
4. Power the servo shield (USB or battery pack)
5. Refer to [hardware/assembly](hardware/assembly/) for detailed connections

### First Test

```python
# Run a simple servo test
from src.python.robot_arm.calibration import set_servo_0deg
# Follow examples in examples/01-first-servo-movement/
```

## 📚 Project Structure

```
github-project/
├── README.md                 # This file
├── LICENSE                   # MIT License
├── .gitignore               # Git ignore rules
├── docs/                    # Documentation
│   ├── hardware-specs.md
│   ├── assembly-guide.md
│   ├── troubleshooting.md
│   └── images/              # Photos & diagrams
├── src/                     # Source code
│   ├── python/              # MicroPython projects
│   │   ├── basic-projects/  # Micro:bit basics
│   │   ├── robot-arm/       # Robot arm control
│   │   └── libraries/       # PCA9685, servo libs
│   └── makecode/            # MakeCode projects
├── hardware/                # Hardware documentation
│   ├── bill-of-materials.md
│   ├── schematics/
│   └── assembly/
├── examples/                # Quick start examples
│   ├── 01-first-servo-movement/
│   ├── 02-joystick-control/
│   └── 03-bluetooth-control/
├── apps/                    # Mobile app info
└── references/              # External resources
```

## 🎮 Control Modes

### 1. Manual Joystick Control
Real-time control using two analog joysticks:
- **Left Joystick**: Base rotation & shoulder
- **Right Joystick**: Elbow & gripper
- Response time: <50ms

### 2. Bluetooth Mobile Control
Remote control via smartphone app:
- Android & iOS compatible
- Virtual joystick interface
- Range: 30-50m
- See `apps/` folder for downloads

### 3. Programmed Sequences
Pre-programmed movement patterns:
- Pick and place routines
- Scanning patterns
- Home position return
- Custom sequence builder

## 📖 Learning Journey

This is my **first micro:bit project**, completed using the comprehensive Keyestudio learning kit. The journey involved:

### Phase 1: Understanding Basics (Projects 1-12)
- Learned micro:bit fundamentals (LED, buttons, sensors)
- Explored built-in peripherals (accelerometer, compass, microphone)
- Practiced MicroPython and MakeCode programming

### Phase 2: Robot Arm Control (Projects 13-19)
- Mastered servo motor control via PWM
- Implemented joystick analog input processing
- Developed Bluetooth communication protocols
- Integrated all systems into cohesive robot control

### Key Learning Outcomes
- **Microcontroller Programming**: From zero to functional robot control
- **Hardware Integration**: Connecting multiple systems (servos, sensors, power)
- **Debugging Skills**: Troubleshooting mechanical and electrical issues
- **Documentation**: Understanding schematics and technical specifications
- **Project Management**: Following assembly instructions and testing procedures

## 🙏 Acknowledgments

This project is based on the **Keyestudio Robot Arm Micro:bit Learning Kit (KS4038/KS4039)**.

### Credits

- **Manufacturer**: Shenzhen Keyestudio Technology Co., Ltd.
- **Official Documentation**: [Keyestudio KS4038 Guide](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/)
- **Product Page**: [Keyestudio Robot Arm Kit](https://www.keyestudio.com/)

### Attribution

All hardware designs, initial code examples, assembly instructions, and schematics are provided by Keyestudio. This repository documents my personal learning experience and code implementations based on their excellent educational kit. 

I highly recommend this kit for anyone interested in learning micro:bit programming and robotics. The comprehensive tutorials and quality components make it ideal for beginners and educators.

### Additional Resources Used

- BBC Micro:bit Educational Foundation
- MicroPython Documentation
- MakeCode Community Examples

## 📄 License

### Code
My code implementations and modifications are released under the **MIT License** - see [LICENSE](LICENSE) file for details.

### Hardware
Hardware design and schematics are © Keyestudio Technology Co., Ltd. Used here for educational purposes with proper attribution.

## 🔗 Useful Links

- [Micro:bit Foundation](https://microbit.org/) - Official micro:bit resources
- [MakeCode Editor](https://makecode.microbit.org/) - Visual programming
- [MicroPython Documentation](https://microbit-micropython.readthedocs.io/) - Python for micro:bit
- [Keyestudio Official Site](https://www.keyestudio.com/) - Hardware supplier
- [PCA9685 Datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf) - Servo controller specs

## 🎥 Demo & Gallery

### Assembly Process
*Coming soon - Photos of assembly stages*

### Robot in Action
*Coming soon - Video demonstrations*

### Control Examples
*Coming soon - Screenshots of code and operation*

## 🤝 Contributing

While this is a personal learning project, I welcome:
- Bug reports and fixes
- Code optimization suggestions
- Additional example programs
- Documentation improvements

Feel free to open issues or submit pull requests!

## 📧 Contact

**Shameek Vats**
- GitHub: [@shameekvats](https://github.com/shameekvats)
- Project Link: [https://github.com/shameekvats/microbit-robot-arm](https://github.com/shameekvats/microbit-robot-arm)

## 🌟 Project Status

**Current Status**: ✅ Active - Assembled and Functional

**Completed**:
- Hardware assembly
- Basic servo control
- Joystick integration
- Bluetooth connectivity
- Calibration scripts

**Future Enhancements**:
- Computer vision integration (micro:bit V2 camera)
- Advanced pick-and-place algorithms
- Web-based control interface
- Machine learning for gesture control
- Multi-arm coordination

---

<div align="center">

**⭐ If you found this project helpful, please give it a star! ⭐**

*Built with ❤️ using BBC micro:bit and Keyestudio hardware*

**#microbit #robotics #STEM #MicroPython #IoT**

</div>
