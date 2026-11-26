"""Hardware abstraction layer separating implemented, simulated, and planned capabilities."""

from dataclasses import dataclass, asdict


@dataclass
class HardwareState:
    shoulder_posture: str = "idle"
    touch_count: int = 0
    camera_indicator: str = "off"
    serial_link: str = "disconnected"
    adapter_mode: str = "simulated"


class SimulatedHardwareAdapter:
    """Provides deterministic hardware responses until physical sensors and servos are attached."""

    def __init__(self) -> None:
        self.state = HardwareState()

    def trigger_touch(self) -> str:
        self.state.touch_count += 1
        return f"Simulated capacitive touch detected (total: {self.state.touch_count})."

    def set_shoulder_idle(self) -> str:
        self.state.shoulder_posture = "shoulder_idle"
        return "NekoTrip settles into shoulder mode."

    def capture_photo(self) -> str:
        self.state.camera_indicator = "simulated-indicator"
        return "Camera module is not connected in this public demo."

    def snapshot(self) -> dict[str, object]:
        return asdict(self.state)

    @staticmethod
    def feature_matrix() -> dict[str, list[str]]:
        return {
            "implemented": [
                "Mood state machine and text faces",
                "Offline phrasebook (French, English, Serbian, Russian, German, Japanese)",
                "Bounded travel journal with local save and delete controls",
                "Support prompts and two-step emergency confirmation flow",
                "Read-only JSON status bridge for Calista AI",
            ],
            "simulated": [
                "Capacitive touch sensor reaction",
                "Shoulder posture servo control",
                "Camera capture trigger and indicator state",
                "Emergency confirmation without external dispatch",
            ],
            "planned": [
                "Physical Raspberry Pi GPIO / I2C mini-display integration",
                "ESP32 serial / wireless telemetry bridge",
                "Camera module with hardware capture LED",
                "Battery voltage monitor and physical enclosure",
            ],
        }
