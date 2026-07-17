from datetime import datetime


class RobotBrain:
    def __init__(self):
        self.mood = "calm"
        self.journal = []

    def face(self):
        faces = {"calm": "(=^･ω･^=)", "happy": "(=^‿^=)", "sleepy": "(=-ω-=)"}
        return faces.get(self.mood, faces["calm"])

    def react_to_petting(self):
        self.mood = "happy"
        return "NekoTrip purrs and looks happier."

    def add_journal_note(self, note):
        if not note:
            return "Write something before saving the note."
        self.journal.append({"time": datetime.now().isoformat(timespec="seconds"), "text": note})
        return "Journal note saved for this session."

    def give_support(self, feeling):
        if not feeling:
            return "Tell NekoTrip how you are feeling."
        return "Take a breath. You can pause, check your surroundings, and decide on the next small step."

    def translate(self, text, target):
        phrasebook = {
            ("bonjour", "en"): "hello",
            ("hello", "fr"): "bonjour",
            ("merci", "ja"): "ありがとう",
            ("thank you", "ja"): "ありがとう",
        }
        cleaned = text.strip().lower()
        if not cleaned:
            return "Enter a phrase to translate."
        return phrasebook.get((cleaned, target), "Phrase not available in the offline demo yet.")

    def set_mood(self, mood):
        if mood not in {"calm", "happy", "sleepy"}:
            return "Unknown mood."
        self.mood = mood
        return f"Mood changed to {mood}."

    def shoulder_idle(self):
        self.mood = "calm"
        return "NekoTrip settles into shoulder mode."

    def take_photo(self):
        return "Camera module is not connected in this public demo."

    def emergency_flow(self, reason, confirmed):
        if not confirmed:
            return "Emergency action cancelled."
        if not reason.strip():
            return "Add a short reason before confirming."
        return "Emergency request prepared. This demo does not contact emergency services."
