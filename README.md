# NekoTrip

NekoTrip is an early software prototype for a connected travel companion. I started it to explore how a Raspberry Pi, a lightweight Flask web interface, and physical sensors could work together in one modular project.

The public repository focuses on the software layer and simulated companion interactions while physical hardware (motors, touch sensor, camera module, and enclosure) remains a planned step. NekoTrip is also designed to connect into the broader Calista AI ecosystem.

## Architecture

The codebase separates concerns under `robot/`:

- `robot/mood.py`: mood state machine (`calm`, `happy`, `sleepy`, `alert`) and text faces
- `robot/phrasebook.py`: offline phrasebook supporting French, English, Serbian, Russian, German, and Japanese
- `robot/journal.py`: bounded travel journal with safe local JSON persistence and delete controls
- `robot/hardware.py`: hardware abstraction layer distinguishing implemented, simulated, and planned features
- `robot/safety.py`: grounded support prompts and two-step emergency confirmation demo
- `robot/brain.py`: facade coordinating all modules and exposing a read-only status snapshot

## Prototype status

- **Implemented**: modular Python core, Flask dashboard with CSRF/CSP protection, light/dark UI, 6-language offline phrasebook, persistent local travel journal with delete/clear actions, support prompts, and `/api/status` JSON bridge.
- **Simulated**: capacitive touch counter, shoulder posture servo state, camera capture indicator, and emergency confirmation workflow.
- **Planned**: Raspberry Pi GPIO/I2C display integration, ESP32 serial/wireless link, physical camera module, and battery telemetry.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

Console demo (pure Python standard library):

```bash
python3 main.py
```

Tests:

```bash
python3 -m unittest discover -s tests
```

(`pytest` is also supported if installed.)

## Safety

NekoTrip is not a medical device, therapist, or emergency service. The emergency flow is strictly a confirmation demo and does not call, message, or locate anyone.

## Author

Alice P. — 2026.

## License

All rights reserved — © 2026 Alice P.
You may run this prototype locally for personal study and evaluation with clear attribution, but redistribution, modification, or commercial/public reuse requires prior written permission. See [LICENSE](LICENSE).
