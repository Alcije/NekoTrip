# Hardware Plan

## Prototype version

- Raspberry Pi 4 or Raspberry Pi Zero 2 W
- Pi Camera or USB camera
- OLED/LCD display for the face
- Capacitive touch sensor
- Small speaker
- Power bank
- 2 to 4 servos for head/ear movement

## More advanced version

- 4 small legs with micro servos
- IMU sensor to balance shoulder mode
- GPS module for travel logging
- LTE module for emergency messages
- Microphone for voice commands
- 3D printed cat-like shell

## Shoulder behavior idea

When nothing happens, the robot goes into shoulder mode:

- low movement
- sleepy face
- no motor noise
- waits for touch, voice or movement

## Cat walking idea

The walking system can begin as a simple servo sequence:

1. front left
2. back right
3. front right
4. back left

It will not be perfect at first, but it is enough for a first prototype.
