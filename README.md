# NekoTrip

NekoTrip is an early software prototype for a small travel companion robot. I started it to explore how a Raspberry Pi, a simple web interface and later some physical sensors could work together in one project.

The public repository focuses on the parts that can run without the robot body: mood changes, a small offline phrasebook, journal input, support messages and a simulated emergency flow. Camera, motors, touch sensors and the physical shell are still planned hardware work.

It will later, also be part of another project called Calista AI.

## What works in this version

- Flask dashboard
- console demo
- three mood states and simple text faces
- small French/English/Japanese offline phrasebook
- session journal input
- simulated shoulder, camera and emergency actions
- basic tests for the behaviour module

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

Tests:

```bash
pytest
```

## Current limits

This is not yet a finished robot and the repository does not claim otherwise. The camera action is simulated, journal entries are kept only for the current session, and no emergency service is contacted. The hardware version will need a separate power, enclosure and safety review before being used outside a desk prototype.

## Next build steps

1. connect a capacitive touch sensor and a small display;
2. add a camera module with an explicit capture indicator;
3. save journal entries locally with a clear delete option;
4. prototype one servo movement before attempting a full shoulder mechanism;
5. document the wiring and power measurements with real photos.

## Why the repository is public

This is the public, simplified version of the project. It shows the architecture and the working software demo. More experimental work, personal notes and unfinished hardware research are kept outside this repository until they are safe and documented well enough to publish.

## Safety

NekoTrip is not a medical device, therapist or emergency service. The emergency screen is only a confirmation demo. It does not call, message or locate anyone.

## Author

Alice P. — 2026.
