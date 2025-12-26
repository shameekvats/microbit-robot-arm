# Troubleshooting Guide

## Common Issues and Solutions for Keyestudio Robot Arm

This guide covers common problems you might encounter while building and operating your micro:bit robot arm, along with detailed solutions.

---

## 🔋 Power Issues

### Servos Don't Move / No Response

**Symptoms**: Servos are connected but don't respond to commands

**Possible Causes & Solutions**:

1. **Insufficient Power**
   - ❌ Problem: USB power alone can't drive multiple servos
   - ✅ Solution: Use battery pack (6×AA) connected to terminal block
   - Minimum: 7.2V, 1.5A

2. **Wrong Polarity**
   - ❌ Problem: Battery connected backwards
   - ✅ Solution: Red wire → + terminal, Black → − terminal
   - Check before powering on!

3. **Weak Batteries**
   - ❌ Problem: Battery voltage too low (<6V)
   - ✅ Solution: Replace with fresh batteries
   - Test with multimeter: should read >7V

4. **Connection Loose**
   - ❌ Problem: Terminal block screws not tight
   - ✅ Solution: Use screwdriver to firmly tighten connections

### Micro:bit Resets When Servos Move

**Symptoms**: Micro:bit restarts or display flickers during servo operation

**Cause**: Voltage drop due to servo current draw

**Solutions**:
1. Use separate power for servos (battery) and micro:bit (USB)
2. Use higher capacity batteries (e.g., rechargeable 2000mAh+)
3. Add capacitor across power terminals (100-470µF)
4. Don't move all servos simultaneously in code

---

## 🔌 Connection Issues

### Servo Connected But Not Working

**Diagnostic Steps**:

1. **Check Channel Assignment**
   ```python
   # Verify servo is on correct channel
   Base → Channel 4 (S4)
   Shoulder → Channel 5 (S5)
   Elbow → Channel 6 (S6)
   Gripper → Channel 7 (S7)
   ```

2. **Check Wire Order**
   - Servo wires: Brown (G) - Red (V) - Orange (S)
   - Shield pins: G - V - S (left to right)
   - Ensure wires are in correct order!

3. **Test Servo Individually**
   ```python
   # Simple test for channel 4
   from microbit import *
   from PCA9685 import *
   from servo import *
   
   pwm = PCA9685.PCA9685(i2c)
   pwm.set_pwm_freq(60)
   s1 = Servos(i2c)
   s1.position(4, 90)  # Should move to center
   ```

4. **Check Servo Health**
   - Disconnect from shield
   - Connect to working servo tester
   - If still doesn't work → faulty servo

### Joystick Not Responding

**Symptoms**: Servos don't move when joystick is operated

**Solutions**:

1. **Verify Pin Connections**
   ```
   Left Joystick:
   - VRx → P0
   - VRy → P1
   - SW → P8
   
   Right Joystick:
   - VRx → P2
   - VRy → P3
   - SW → P12
   ```

2. **Check Joystick Output**
   ```python
   from microbit import *
   
   while True:
       x = pin0.read_analog()  # Should be 0-1023
       y = pin1.read_analog()
       print("X:", x, "Y:", y)
       sleep(100)
   ```
   - Center position: ~512
   - Full left/down: ~0
   - Full right/up: ~1023

3. **Power Issues**
   - Joystick needs 3.3V-5V supply
   - Check GND and +5V connections
   - Verify pins not damaged

4. **Code Check**
   - Ensure joystick values are being read
   - Check mapping from joystick to servo angles
   - Verify deadzone settings

---

## ⚙️ Mechanical Issues

### Servo Jitters or Oscillates

**Symptoms**: Servo vibrates or moves erratically even when it should be still

**Causes & Solutions**:

1. **Inadequate Power**
   - Voltage sag under load
   - Solution: Better power supply, larger batteries

2. **Code Issue - No Deadzone**
   ```python
   # Add deadzone to joystick input
   def apply_deadzone(value, center=512, zone=20):
       if abs(value - center) < zone:
           return center  # In deadzone, return center
       return value
   
   x = apply_deadzone(pin0.read_analog())
   ```

3. **Mechanical Binding**
   - Check arm moves freely by hand
   - Loosen tight screws slightly
   - Ensure no parts rubbing

4. **Electrical Noise**
   - Add 0.1µF capacitor near servo power
   - Shorten servo wires if possible
   - Keep power wires away from signal wires

### Arm Droops or Can't Hold Position

**Symptoms**: Arm falls under its own weight

**Solutions**:

1. **Servo Stall Torque Insufficient**
   - Reduce load (lighter gripper, smaller payload)
   - Use metal gear servo (higher torque)
   - Adjust arm position to reduce moment

2. **Servo Not Receiving Power**
   - Check power connections
   - Verify voltage at servo pins (should be 5V)

3. **Servo Damaged**
   - Test servo separately
   - May need replacement

### Limited Range of Motion

**Symptoms**: Servo only moves part of expected 180° range

**Causes & Solutions**:

1. **Mechanical Obstruction**
   - Check for parts hitting each other
   - Verify clearance throughout range
   - Adjust mounting if needed

2. **Code Limits**
   ```python
   # Check and adjust angle limits
   MIN_ANGLE = 0   # May need adjustment
   MAX_ANGLE = 180 # May need adjustment
   
   # Some servos: 10-170° is safer
   ```

3. **PWM Pulse Width**
   ```python
   # Default: 500-2500 µs
   # Some servos need different range
   # Adjust in servo.py library if needed
   ```

4. **Servo Horn Misaligned**
   - Remove servo horn
   - Set servo to 90° in code
   - Reattach horn perpendicular to body
   - Retighten

---

## 💻 Software Issues

### Code Upload Fails

**Symptoms**: Can't flash program to micro:bit

**Solutions**:

1. **Driver Issues (Windows)**
   - Install latest micro:bit driver
   - See [3. Install Microbit Driver] folder
   - Restart computer after installation

2. **USB Cable Problem**
   - Try different cable (must be data cable, not charge-only)
   - Clean micro:bit USB port
   - Try different USB port on computer

3. **File System Full**
   - Delete old programs from micro:bit
   - Only keep essential files

4. **Permissions (Mac/Linux)**
   ```bash
   # Add user to dialout group (Linux)
   sudo usermod -a -G dialout $USER
   # Log out and back in
   ```

### Import Errors / Library Not Found

**Symptoms**: `ImportError: no module named 'PCA9685'` or similar

**Solutions**:

1. **Libraries Not Uploaded**
   - Must copy `PCA9685.py` and `servo.py` to micro:bit
   - Use Mu Editor "Files" button
   - Or use microfs/uflash tools

2. **File Names Case-Sensitive**
   - Ensure exact name: `PCA9685.py` (not `pca9685.py`)

3. **Memory Full**
   - Delete unused files
   - Minimize code comments
   - Use shorter variable names if desperate

### Servos Move to Wrong Angles

**Symptoms**: Command servo to 90° but moves to different position

**Solutions**:

1. **Calibration Needed**
   ```python
   # Run calibration scripts
   # Adjust offsets if needed
   SERVO_1_OFFSET = 0  # Add offset (-10 to +10)
   angle_corrected = angle + SERVO_1_OFFSET
   ```

2. **Angle Calculation Error**
   ```python
   # Verify mapping
   joystick_value = 512  # Center
   # Should map to:
   servo_angle = 90  # Center
   
   # Linear mapping:
   angle = (joystick_value / 1023) * 180
   ```

3. **Channel Mismatch**
   - Double-check physical servo channel
   - Verify code uses same channel number

---

## 📡 Bluetooth Issues

### Can't Connect to Mobile App

**Symptoms**: App can't find or connect to micro:bit

**Solutions**:

1. **Bluetooth Not Enabled in Code**
   ```python
   import radio
   radio.on()  # Enable radio
   # Or use Bluetooth libraries
   ```

2. **Pairing Required**
   - Press Button A+B to enter pairing mode
   - Follow app pairing instructions
   - Enter code shown on LED display

3. **Out of Range**
   - Move closer (within 10m for first connection)
   - Remove obstacles
   - Check phone Bluetooth is on

4. **Wrong App Version**
   - Update to latest app version
   - Check app compatibility with micro:bit V1 vs V2

5. **Multiple Devices**
   - Other micro:bits nearby can interfere
   - Use unique names/IDs

---

## 🔧 Hardware Diagnostics

### Complete System Check

Run these tests in order:

1. **Power Test**
   ```python
   # Display should show heart
   from microbit import *
   display.show(Image.HEART)
   ```
   ✅ Pass: LED displays heart  
   ❌ Fail: Check USB/battery power

2. **I2C Communication Test**
   ```python
   from microbit import *
   # Should show 0x40 (PCA9685 address)
   devices = i2c.scan()
   print(devices)  # [64] or [0x40]
   ```
   ✅ Pass: Shows [64]  
   ❌ Fail: Check servo shield connection

3. **Servo Test**
   ```python
   # Each servo should move
   from servo import *
   s = Servos(i2c)
   for channel in [4, 5, 6, 7]:
       s.position(channel, 90)
       sleep(1000)
   ```
   ✅ Pass: All servos move  
   ❌ Fail: Check power and connections

4. **Joystick Test**
   ```python
   from microbit import *
   # Should show changing numbers
   while True:
       print(pin0.read_analog())
       sleep(100)
   ```
   ✅ Pass: Values change with joystick  
   ❌ Fail: Check joystick connections

---

## 🛠️ Advanced Troubleshooting

### Intermittent Issues

**Random disconnections, glitches, resets**

**Solutions**:
1. Check all connections for corrosion
2. Re-seat micro:bit in shield socket
3. Check for loose screws causing shorts
4. Add ferrite beads to servo wires (reduce EMI)
5. Use shorter wires where possible

### Overheating Issues

**Components getting hot**

**Actions**:
1. **Servo overheating**: Reduce load or duty cycle
2. **Shield overheating**: Check for shorts, reduce current draw
3. **Battery overheating**: Check polarity, use quality batteries
4. ⚠️ **Disconnect immediately if smells, smoke, or excessive heat**

### Data Corruption

**Programs work then stop working**

**Solutions**:
1. Reflash micro:bit firmware
2. Format micro:bit (delete all files)
3. Re-upload fresh code
4. Check for static discharge issues

---

## 📞 Getting Additional Help

### Before Asking for Help

Gather this information:
- ✅ Exact error message (screenshot/photo)
- ✅ Code you're running
- ✅ Hardware setup (photos)
- ✅ Power supply details
- ✅ What you've already tried

### Resources

1. **Official Documentation**
   - [Keyestudio Support](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/)
   - [Micro:bit Support](https://support.microbit.org/)

2. **Community Forums**
   - Micro:bit Community
   - Arduino/Servo Forums
   - Reddit r/microbit

3. **This Repository**
   - Open an issue on GitHub
   - Include diagnostic information
   - Tag with "troubleshooting"

---

## 🔍 Common Error Messages

### "I2C write error"
- **Cause**: Can't communicate with PCA9685
- **Fix**: Check micro:bit seated properly, verify I2C connections

### "Memory allocation failed"
- **Cause**: Not enough RAM
- **Fix**: Reduce code size, remove unused imports, simplify

### "OSError: [Errno 5] EIO"
- **Cause**: I/O error, usually I2C
- **Fix**: Check connections, power cycle system

### "ImportError: no module named X"
- **Cause**: Library not on micro:bit
- **Fix**: Upload required .py library files

---

## ✅ Preventive Maintenance

### Regular Checks

**Weekly** (if used daily):
- Tighten any loose screws
- Check wire connections
- Clean dust from electronics

**Monthly**:
- Inspect servo gears for wear
- Check battery holder contacts
- Verify servo horn attachments

**After Heavy Use**:
- Check for hot components
- Inspect for physical damage
- Test full range of motion

### Best Practices

- ✅ Always disconnect power before changing connections
- ✅ Use quality batteries (good brand, fresh/recharged)
- ✅ Keep code organized and commented
- ✅ Test changes incrementally
- ✅ Save backup copies of working code
- ❌ Don't force mechanical parts
- ❌ Don't exceed servo load ratings
- ❌ Don't operate in extreme temperatures

---

**Still Having Issues?**

If your problem isn't covered here:
1. Check the [hardware specifications](hardware-specs.md)
2. Review the [assembly guide](assembly-guide.md)
3. Consult the official Keyestudio documentation
4. Open an issue on this GitHub repository with details

---

**Document Version**: 1.0  
**Last Updated**: December 26, 2025  
**Author**: Shameek Vats
