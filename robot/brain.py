import json
from pathlib import Path

from .camera import CameraMemory
from .emergency import EmergencyHelper
from .emotions import EmotionEngine
from .journal import TravelJournal
from .movement import MovementController
from .support import MoralSupport
from .translator import SimpleTranslator


class RobotBrain:
    def __init__(self):
        self.config = self._load_config()
        self.name = self.config.get("robot_name", "NekoTrip")
        self.emotions = EmotionEngine()
        self.translator = SimpleTranslator()
        self.journal = TravelJournal()
        self.camera = CameraMemory(self.config)
        self.support = MoralSupport()
        self.movement = MovementController()
        self.emergency = EmergencyHelper(self.config)
        self.mood = "curious"

    def _load_config(self):
        path = Path("config.json")
        if not path.exists():
            path = Path("config.example.json")
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return {}

    def face(self):
        return self.emotions.face_for(self.mood)

    def describe_mood(self):
        return f"{self.name} feels {self.mood}. Face: {self.face()}"

    def set_mood(self, mood):
        self.mood = self.emotions.clean_mood(mood)
        return self.describe_mood()

    def react_to_petting(self):
        self.mood = "happy"
        self.movement.small_happy_move()
        return f"{self.name} purrs softly and looks happy {self.face()}"

    def translate(self, text, target):
        self.mood = "focused"
        result = self.translator.translate(text, target)
        return f"{self.face()} {result}"

    def take_photo(self):
        self.mood = "curious"
        filename = self.camera.capture()
        return f"{self.face()} I saved this memory: {filename}"

    def add_journal_note(self, note):
        if not note:
            self.mood = "confused"
            return "Write a small note first, even just one sentence."
        self.journal.add(note, mood=self.mood)
        self.mood = "soft"
        return f"{self.face()} I added it to the travel journal."

    def give_support(self, feeling):
        self.mood = "caring"
        return f"{self.face()} {self.support.answer(feeling)}"

    def shoulder_idle(self):
        self.mood = "sleepy"
        return self.movement.shoulder_mode(self.name, self.face())

    def emergency_flow(self, reason, confirmed=False):
        self.mood = "alert"
        return self.emergency.prepare_alert(reason, confirmed)
