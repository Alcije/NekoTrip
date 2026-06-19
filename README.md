# NekoTrip Companion Robot

NekoTrip is a prototype for a small autonomous travel companion robot. The idea is to create a cute shoulder robot that behaves a bit like a cat: it can stay calm on your shoulder, react when you pet it, change its facial expression depending on the mood, take travel photos, keep a journal, translate simple phrases, and provide emotional support when someone feels stressed during a trip.

This repository is a complete project base, made to be expanded step by step. Some parts can run now on a normal computer or Raspberry Pi. Other parts are hardware placeholders because they depend on motors, servos, sensors, a camera module, and the robot body.

## Main Features

- Mood system with different robot faces.
- Simple translation module for French, English and Japanese.
- Camera capture system for travel memories.
- Local travel journal stored in JSON.
- Emotional support responses.
- Petting reaction using a touch sensor or a simulated button.
- Shoulder idle mode.
- Basic autonomous behavior loop.
- Flask dashboard to control the robot from a browser.
- Emergency helper with confirmation and configurable emergency contact.
- Modular code structure so the project can grow later.

## Important Safety Note

The emergency feature in this prototype does not automatically call the police. It prepares an emergency alert flow and asks for confirmation. Real emergency calling must be implemented carefully according to local laws, device permissions, SIM/network availability, and false-call prevention.

## Project Structure

```text
NekoTrip/
├── app.py                         # Flask dashboard
├── main.py                        # robot loop / console mode
├── requirements.txt
├── config.example.json
├── data/
│   ├── journal.json
│   └── memories.json
├── docs/
│   ├── architecture.md
│   ├── build_notes.md
│   ├── hardware_plan.md
│   └── roadmap.md
├── robot/
│   ├── brain.py
│   ├── camera.py
│   ├── emotions.py
│   ├── emergency.py
│   ├── journal.py
│   ├── movement.py
│   ├── support.py
│   ├── touch.py
│   └── translator.py
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Quick Start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp config.example.json config.json
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Run Console Mode

```bash
python main.py
```

This mode simulates the robot behavior without a web interface.

## Hardware Idea

For a real version, the robot could use:

- Raspberry Pi 4 / 5 or Raspberry Pi Zero 2 W.
- Pi Camera or USB camera.
- Small OLED / LCD screen for the face.
- Capacitive touch sensor for petting.
- IMU sensor to detect movement and shoulder position.
- Servo motors for head movement and small legs.
- Speaker and microphone.
- Battery pack.
- Optional GPS module.
- Optional LTE module for emergency communication.

## Current Languages

The translator currently supports basic phrases in:

- English
- French
- Japanese

It uses a small local phrasebook so the prototype can work offline. Later, it can be connected to a real translation API or local AI model.

## Robot Personality

NekoTrip is designed to feel gentle, cute and reassuring. It does not replace a real emergency service, doctor, therapist or human contact, but it can help someone feel less alone while travelling.

## GitHub Description

A prototype travel companion robot that translates simple phrases, captures memories, keeps a journal, reacts to touch, changes facial expressions, offers emotional support, and explores robotics, Raspberry Pi, Flask, sensors, camera systems and autonomous behavior.
