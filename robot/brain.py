"""Facade coordinating NekoTrip behaviour modules."""

from pathlib import Path

from robot.hardware import SimulatedHardwareAdapter
from robot.journal import TravelJournal
from robot.mood import MoodEngine
from robot.phrasebook import OfflinePhrasebook, SUPPORTED_LANGUAGES
from robot.safety import SafetyCompanion


class RobotBrain:
    """Coordinates mood, phrasebook, journal, hardware simulation, and safety flows."""

    def __init__(self, journal_path: Path | None = None, data_dir: Path | None = None) -> None:
        self.mood_engine = MoodEngine()
        self.phrasebook = OfflinePhrasebook()
        self.journal_store = TravelJournal(storage_path=journal_path, base_dir=data_dir)
        self.hardware = SimulatedHardwareAdapter()
        self.safety = SafetyCompanion()

    @property
    def mood(self) -> str:
        return self.mood_engine.mood

    @mood.setter
    def mood(self, value: str) -> None:
        self.mood_engine.mood = value

    @property
    def journal(self) -> list[dict[str, str]]:
        return self.journal_store.entries

    def face(self) -> str:
        return self.mood_engine.face()

    def react_to_petting(self) -> str:
        self.hardware.trigger_touch()
        return self.mood_engine.react_to_petting()

    def add_journal_note(self, note: str) -> str:
        return self.journal_store.add(note)

    def delete_journal_note(self, index: int) -> str:
        return self.journal_store.delete(index)

    def clear_journal(self) -> str:
        return self.journal_store.clear()

    def give_support(self, feeling: str) -> str:
        return self.safety.give_support(feeling)

    def translate(self, text: str, target: str) -> str:
        return self.phrasebook.translate(text, target)

    def set_mood(self, mood: str) -> str:
        _, msg = self.mood_engine.set_mood(mood)
        return msg

    def shoulder_idle(self) -> str:
        self.hardware.set_shoulder_idle()
        return self.mood_engine.settle_shoulder()

    def take_photo(self) -> str:
        return self.hardware.capture_photo()

    def emergency_flow(self, reason: str, confirmed: bool) -> str:
        if confirmed and (reason or "").strip():
            self.mood_engine.set_mood("alert")
        return self.safety.emergency_flow(reason, confirmed)

    def status_snapshot(self) -> dict[str, object]:
        return {
            "service": "nekotrip",
            "mood": self.mood,
            "face": self.face(),
            "journal_count": len(self.journal),
            "supported_languages": list(SUPPORTED_LANGUAGES.keys()),
            "hardware": self.hardware.snapshot(),
            "features": self.hardware.feature_matrix(),
        }
