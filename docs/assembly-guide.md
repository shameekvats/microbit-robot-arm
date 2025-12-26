# Assembly Guide

## Keyestudio Robot Arm - Assembly Reference

> **Note**: This document provides a reference guide for assembly. For detailed step-by-step instructions with images, please refer to the [official Keyestudio documentation](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/docs/2.%20Product%20Installation/InstallationSteps.html).

---

## ⚠️ Before You Begin

### Safety Precautions

- Work on a clean, flat surface
- Keep small parts away from children
- Be careful with sharp edges on acrylic parts
- Disconnect power when making connections
- Don't force screws or components

### Tools Required

Included in kit:
- ✅ Phillips screwdriver (cross head)
- ✅ Slotted screwdriver (flat head)
- ✅ Wrench

Additional helpful tools:
- Small pliers
- Tweezers (for small screws)
- Wire strippers (if needed)

### Assembly Time

- **Estimated Time**: 2-3 hours
- **Difficulty Level**: Intermediate
- **Recommended**: Work with instruction manual nearby

---

## Assembly Sequence Overview

```
1. Prepare Components → 2. Build Base → 3. Assemble Arm Segments
                                              ↓
6. Test System ← 5. Connect Electronics ← 4. Mount Servos
```

---

## Step 1: Component Preparation & Inspection

### Check Your Components

| Category | Components |
|----------|------------|
| **Controllers** | Micro:bit (if KS4038), Servo Shield |
| **Servos** | 3× SG90, 1× MG90S (metal gear) |
| **Modules** | 2× Joystick modules |
| **Mechanical** | Acrylic parts (5-7 pieces) |
| **Fasteners** | 100+ screws, nuts, pillars (see BOM) |
| **Cables** | DuPont wires, USB cable |
| **Power** | Battery holder |

### Sort Components

1. **Separate screws by size** into small containers
2. **Identify servo positions**:
   - MG90S (metal gear) → Base rotation
   - SG90 (plastic) → Shoulder, elbow, gripper
3. **Check acrylic parts** for protective film (peel off before assembly)
4. **Test servos** individually before installation (optional but recommended)

---

## Step 2: Base Assembly

### 2.1 Mount Base Servo (MG90S)

The metal gear servo provides the torque needed for base rotation.

1. Position the MG90S servo in the base mount
2. Align screw holes
3. Secure with **M2×5mm self-tapping screws** (4 screws)
4. Ensure servo arm is at neutral position

### 2.2 Attach Base Plate

1. Use **M3×10mm screws** and **M3 nuts**
2. Create base platform using copper pillars for height
3. Ensure stable, level surface

---

## Step 3: Arm Segment Assembly

### 3.1 Shoulder Servo (SG90)

1. Mount servo to lower arm segment
2. Use servo mount bracket
3. Secure with **M2×5mm screws**
4. Attach servo horn to base servo

### 3.2 Elbow Servo (SG90)

1. Position at joint between lower and upper arm
2. Mount with servo bracket
3. Connect upper arm segment to servo horn
4. Test range of motion (should be 180°)

### 3.3 Gripper Servo (SG90)

1. Mount at end of upper arm
2. Attach gripper mechanism
3. Install gripper "fingers" (acrylic pieces)
4. Adjust for smooth open/close action
5. Secure with **M3 self-locking nuts** to prevent loosening

---

## Step 4: Servo Shield Mounting

### 4.1 Prepare Servo Shield

1. Inspect PCA9685 board
2. Check terminal blocks are secure
3. Verify I2C pins are clean

### 4.2 Mount to Base

1. Use **M3×24+6mm copper pillars** for standoffs
2. Position shield above base (allows wire routing)
3. Secure with **M3×6mm screws**
4. Leave access to USB port and terminals

### 4.3 Insert Micro:bit

1. Align micro:bit edge connector with servo shield socket
2. Gently push until fully seated
3. Ensure LED matrix faces up
4. Check that pins are properly connected

---

## Step 5: Electrical Connections

### 5.1 Servo Connections

Connect servos to servo shield channels:

| Servo | Channel | Wire Colors | Function |
|-------|---------|-------------|----------|
| Base (MG90S) | **S4** | Brown-Red-Orange | Base rotation |
| Shoulder (SG90) | **S5** | Brown-Red-Orange | Shoulder |
| Elbow (SG90) | **S6** | Brown-Red-Orange | Elbow |
| Gripper (SG90) | **S7** | Brown-Red-Orange | Gripper |

**Servo Wire Key**:
- Brown/Black → GND (G)
- Red → VCC (V / 5V)
- Orange/Yellow → Signal (S)

⚠️ **Important**: Match wire colors to pins (S-V-G)!

### 5.2 Joystick Connections

Use **DuPont wires** (4-pin) to connect joysticks:

**Left Joystick**:
```
Joystick    →    Servo Shield Pin
GND         →    GND
+5V         →    V (5V)
VRx         →    P0 (Analog)
VRy         →    P1 (Analog)
SW          →    P8 (Digital)
```

**Right Joystick**:
```
Joystick    →    Servo Shield Pin
GND         →    GND
+5V         →    V (5V)
VRx         →    P2 (Analog)
VRy         →    P3 (Analog)
SW          →    P12 (Digital)
```

### 5.3 Power Supply

**Option 1: USB Power (Testing)**
- Connect Micro USB to servo shield
- Good for: 1-2 servos, testing, programming
- Limitation: Max 2A (insufficient for full operation)

**Option 2: Battery Power (Normal Use)**
1. Insert 6× AA batteries into holder
2. Connect red wire → + terminal (positive)
3. Connect black wire → − terminal (negative)
4. ⚠️ **Check polarity carefully!**
5. Recommended: 6× rechargeable NiMH (7.2V)

**Option 3: Dual Power (Recommended)**
- USB for micro:bit logic
- Battery for servo power
- Both connected simultaneously

### 5.4 Cable Management

1. Use **cable ties** (7 included) to bundle wires
2. Route cables along arm segments
3. Leave slack at joints (allow movement)
4. Avoid pinch points
5. Keep wires away from moving parts

---

## Step 6: Calibration & Testing

### 6.1 Pre-Power Checks

✅ Verify all connections are secure  
✅ Check servo channels match code  
✅ Confirm polarity of power connections  
✅ Ensure no shorts or loose wires  
✅ Position arm in safe starting pose  

### 6.2 Initial Power-On

1. **Without servos moving**, apply power
2. Micro:bit LED should light up
3. No smoke, heat, or strange sounds
4. If issue: disconnect immediately

### 6.3 Servo Calibration

Run calibration scripts from `src/python/robot-arm/calibration/`:

```python
# Set each servo to known positions
1. Set Servo 1 to 0°   (Base fully left)
2. Set Servo 2 to 90°  (Shoulder center)
3. Set Servo 3 to 180° (Elbow fully extended)
4. Set Servo 4 to 90°  (Gripper half-open)
```

**If servos don't align correctly**:
- Loosen servo horn
- Reposition at correct angle
- Re-tighten
- Test again

### 6.4 Range of Motion Test

1. Manually move each joint through full range
2. Check for:
   - Smooth movement
   - No binding or grinding
   - Full 180° rotation (or as designed)
   - No wire strain

### 6.5 Joystick Test

1. Move joysticks while monitoring servo response
2. Verify:
   - Correct axis mapping
   - Smooth control
   - Neutral position holds
   - No jitter or oscillation

---

## Common Assembly Issues

### Problem: Servo doesn't move

**Solutions**:
- Check power supply (needs >5V, >1A)
- Verify servo channel in code
- Test servo individually
- Check wire connections (S-V-G)

### Problem: Arm is wobbly

**Solutions**:
- Tighten all screws
- Use self-locking nuts at joints
- Check servo horn attachment
- Add washers for stability

### Problem: Servo jitters or oscillates

**Solutions**:
- Reduce load (check arm balance)
- Improve power supply
- Add deadzone in code
- Check for loose connections

### Problem: Limited rotation range

**Solutions**:
- Check mechanical limits
- Calibrate servo endpoints
- Adjust PWM pulse width values
- Verify code angle limits

### Problem: Gripper won't close

**Solutions**:
- Align gripper servo horn
- Check gripper mechanism alignment
- Adjust servo angle in code
- Lubricate gripper pivot points

---

## Maintenance Tips

### Regular Checks

- **Weekly**: Tighten loose screws
- **Monthly**: Check wire connections
- **After heavy use**: Inspect servo gears
- **Before storage**: Remove batteries

### Cleaning

- Use soft cloth for acrylic parts
- Avoid water on electronics
- Compressed air for dust removal
- Don't use harsh chemicals

### Storage

- Remove batteries if not used for >1 week
- Store in dry, room temperature location
- Keep away from direct sunlight
- Protect from dust with cover

---

## Next Steps After Assembly

1. ✅ Complete assembly
2. ✅ Power and calibration tests
3. 📚 Try example programs
4. 🎮 Test joystick control
5. 📱 Try Bluetooth app control
6. 🚀 Create your own programs!

---

## Additional Resources

### Official Documentation
- [Keyestudio Assembly Guide](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/docs/2.%20Product%20Installation/InstallationSteps.html) - Detailed images
- [Servo Shield Manual](../hardware/schematics/servo-shield-connections.md)

### Troubleshooting
- See [troubleshooting.md](troubleshooting.md) for common issues
- Check [Keyestudio Common Problems](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/)

### Community Support
- Micro:bit Community Forums
- Keyestudio Support
- GitHub Issues (this repo)

---

**Need Help?**  
If you encounter issues not covered here, please:
1. Check the official Keyestudio documentation
2. Review the troubleshooting guide
3. Open an issue on this GitHub repository

---

**Document Version**: 1.0  
**Last Updated**: December 26, 2025  
**Author**: Shameek Vats
