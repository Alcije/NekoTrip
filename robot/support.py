class MoralSupport:
    def answer(self, feeling):
        text = (feeling or "").lower()

        if "stress" in text or "anx" in text or "panic" in text or "peur" in text:
            return "Take one slow breath with me. You are not alone. Look around and name three things you can see."
        if "lost" in text or "perdu" in text:
            return "It is okay. Stop walking for a moment, find a safe public place, and check your map calmly."
        if "sad" in text or "triste" in text:
            return "I am here with you. This moment is hard, but it will pass. Let us write one small note in your journal."
        if "tired" in text or "fatigue" in text:
            return "You did enough for now. A small break, water, and a quiet place can help a lot."
        return "I am here. Tell me one small thing you need right now, and we will go step by step."
