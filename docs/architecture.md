# Architecture

NekoTrip is divided into small modules so each part can be replaced later with real hardware.

## Main layers

1. **Brain**: central controller that connects every module.
2. **Emotion engine**: chooses the robot face depending on mood.
3. **Translator**: local phrasebook for travel sentences.
4. **Camera memory**: saves photos or simulated photo files.
5. **Journal**: stores personal travel notes in JSON.
6. **Support module**: gives simple comforting responses.
7. **Movement controller**: placeholder for cat-like walking and shoulder mode.
8. **Emergency helper**: safe emergency preparation with confirmation.
9. **Flask dashboard**: browser interface for testing the robot.

## Why this structure?

The robot can be tested without real hardware. Later, every placeholder can be connected to Raspberry Pi GPIO, motors, sensors, speakers and a camera.
