# Mobile Apps

## Overview

The Keyestudio Robot Arm can be controlled wirelessly via mobile applications for both Android and iOS devices using Bluetooth connectivity.

---

## Android App

### Download

**Note**: The Android APK file may be included in the original Keyestudio kit documentation or available from:
- Keyestudio official website
- Kit USB drive (if included)
- Official documentation links

### Installation

1. **Enable Unknown Sources** (if needed):
   - Settings → Security → Unknown Sources → Enable
   - Or Settings → Apps → Special Access → Install Unknown Apps

2. **Install APK**:
   - Transfer APK to your Android device
   - Tap the file to install
   - Follow on-screen prompts

### Compatibility

- **Minimum**: Android 5.0 (Lollipop)
- **Recommended**: Android 8.0+ (Oreo)
- **Bluetooth**: BLE 4.0+ required

---

## iOS App

### Download

Available through Apple App Store (if published by Keyestudio).

### Installation

1. Open **App Store**
2. Search for "Keyestudio Robot Arm" or similar
3. Tap **Get** to download
4. Install and open

### Compatibility

- **Minimum**: iOS 10.0
- **Recommended**: iOS 13.0+
- **Bluetooth**: BLE support required

---

## App Features

### Virtual Joystick Control
- Dual joysticks for 4-axis control
- Real-time servo movement
- Customizable deadzone and sensitivity

### Individual Servo Sliders
- Precise angle adjustment (0-180°)
- Lock/unlock specific servos
- Visual position feedback

### Preset Positions
- Save favorite positions
- Quick recall buttons
- Home position
- Calibration positions

### Programmed Sequences
- Record movement sequences
- Play back automatically
- Loop sequences
- Adjustable playback speed

### Settings
- Bluetooth connection management
- Servo speed adjustment
- Calibration offsets
- Connection status

---

## Using the App

### First Time Setup

1. **Power On Robot Arm**:
   - Ensure micro:bit has Bluetooth code flashed
   - Connect battery or USB power

2. **Enable Bluetooth**:
   - On phone: Settings → Bluetooth → ON

3. **Launch App**:
   - Open Keyestudio Robot Arm app

4. **Scan for Devices**:
   - Tap "Scan" or "Connect"
   - Look for "BBC micro:bit [XXXXX]"
   - Select your device

5. **Pair** (if required):
   - May need pairing code
   - Check micro:bit LED display for code
   - Enter code in app

6. **Connected**:
   - Status indicator shows "Connected"
   - Ready to control!

### Basic Operation

**Joystick Mode**:
- Left joystick: Base rotation (X) and shoulder (Y)
- Right joystick: Elbow (Y) and gripper (button)

**Slider Mode**:
- Adjust each servo individually
- Fine control for precise positioning

**Preset Mode**:
- Select pre-programmed positions
- Quick movements to common poses

---

## Troubleshooting

### Cannot Find Device

**Solutions**:
- Check micro:bit is powered on
- Verify Bluetooth code is flashed
- Press A+B on micro:bit for pairing mode
- Restart Bluetooth on phone
- Move closer (within 5m)

### Connection Drops

**Solutions**:
- Check battery level (both devices)
- Reduce distance to device
- Remove obstacles between devices
- Restart app and try again
- Re-flash Bluetooth code to micro:bit

### Commands Not Working

**Solutions**:
- Check connection status
- Verify servos have power
- Test servos with calibration code first
- Check servo channel configuration matches code

### Slow Response

**Solutions**:
- Improve power supply to servos
- Reduce Bluetooth interference
- Close other Bluetooth devices
- Reduce command frequency in settings

---

## Alternative: BBC Micro:bit Official App

If Keyestudio app is unavailable, use the official BBC micro:bit app:

### Features
- Bluetooth connection
- Basic input/output control
- REPL terminal access
- Can send custom commands

### Usage
1. Flash custom Bluetooth control code to micro:bit
2. Use micro:bit app to connect
3. Send commands via terminal or custom interface

---

## Custom App Development

Want to create your own control app?

### Tools
- **Android**: Android Studio, Bluetooth LE API
- **iOS**: Xcode, CoreBluetooth framework
- **Cross-platform**: Flutter, React Native

### Resources
- [micro:bit Bluetooth Profile](https://lancaster-university.github.io/microbit-docs/ble/profile/)
- [Nordic Bluetooth Examples](https://developer.nordicsemi.com/)
- [micro:bit Web Bluetooth](https://microbit.org/get-started/user-guide/web-bluetooth/)

---

## Web-Based Control (Alternative)

Use Web Bluetooth API in Chrome/Edge browser:

```javascript
// Example: Web Bluetooth connection
navigator.bluetooth.requestDevice({
    filters: [{ namePrefix: 'BBC micro:bit' }],
    optionalServices: ['6e400001-b5a3-f393-e0a9-e50e24dcca9e']
})
.then(device => device.gatt.connect())
.then(server => {
    // Connected! Send commands
});
```

Benefits:
- No app installation required
- Works on desktop and mobile
- Easy to customize interface

---

## App Screenshots

*Coming soon - Add screenshots of:*
- Main control screen
- Joystick interface
- Slider controls
- Connection settings
- Preset positions

---

## Future Enhancements

Potential features for app updates:
- [ ] Video streaming (if camera added)
- [ ] Voice control integration
- [ ] Gesture control via phone accelerometer
- [ ] Multiple robot control
- [ ] Sharing preset sequences
- [ ] AR visualization

---

## Feedback & Support

### Report Issues
- Keyestudio official support
- App store reviews (include device/OS info)
- GitHub repository issues (this project)

### Feature Requests
- Contact Keyestudio
- Community forums
- Contribute to open-source alternatives

---

## Legal & Privacy

- Check app permissions before installing
- Bluetooth pairing is encrypted
- No internet connection required for operation
- Review privacy policy in app store listing

---

**Document Version**: 1.0  
**Last Updated**: December 26, 2025  
**Author**: Shameek Vats

---

**Note**: For specific app download links and latest versions, please refer to:
- [Keyestudio Official Documentation](https://docs.keyestudio.com/projects/KS4038-KS4039/en/latest/)
- Original kit documentation
- Keyestudio support channels
