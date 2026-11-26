"""Mood state machine and face expressions for NekoTrip."""

VALID_MOODS = ("calm", "happy", "sleepy", "alert")

FACES = {
    "calm": "(=^･ω･^=)",
    "happy": "(=^‿^=)",
    "sleepy": "(=-ω-=)",
    "alert": "(=⊙ω⊙=)",
}


class MoodEngine:
    """Tracks NekoTrip's current mood state and corresponding text face."""

    def __init__(self, initial_mood: str = "calm") -> None:
        self.mood = initial_mood if initial_mood in VALID_MOODS else "calm"

    def face(self) -> str:
        return FACES.get(self.mood, FACES["calm"])

    def set_mood(self, mood: str) -> tuple[bool, str]:
        normalized = mood.strip().lower()
        if normalized not in VALID_MOODS:
            return False, "Unknown mood."
        self.mood = normalized
        return True, f"Mood changed to {normalized}."

    def react_to_petting(self) -> str:
        self.mood = "happy"
        return "NekoTrip purrs and looks happier."

    def settle_shoulder(self) -> str:
        self.mood = "calm"
        return "NekoTrip settles into shoulder mode."
