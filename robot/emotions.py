class EmotionEngine:
    def __init__(self):
        self.faces = {
            "happy": "(^‿^)",
            "calm": "(=^.^=)",
            "curious": "(•̀ᴗ•́ )",
            "focused": "(ಠ_ಠ)",
            "soft": "(˶ᵔ ᵕ ᵔ˶)",
            "caring": "(｡•́‿•̀｡)",
            "sleepy": "(-.-) zzz",
            "alert": "(⚆_⚆)",
            "confused": "(?_?)",
            "sad": "(｡•́︿•̀｡)"
        }

    def clean_mood(self, mood):
        mood = (mood or "calm").lower().strip()
        if mood not in self.faces:
            return "calm"
        return mood

    def face_for(self, mood):
        return self.faces.get(mood, self.faces["calm"])
