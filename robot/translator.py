class SimpleTranslator:
    def __init__(self):
        self.phrases = {
            "hello": {"fr": "bonjour", "ja": "こんにちは", "en": "hello"},
            "thank you": {"fr": "merci", "ja": "ありがとう", "en": "thank you"},
            "where is the station": {
                "fr": "où est la gare ?",
                "ja": "えきはどこですか？",
                "en": "where is the station?"
            },
            "i need help": {
                "fr": "j'ai besoin d'aide",
                "ja": "たすけてください",
                "en": "I need help"
            },
            "i am lost": {
                "fr": "je suis perdu(e)",
                "ja": "みちにまよいました",
                "en": "I am lost"
            },
            "how much is it": {
                "fr": "combien ça coûte ?",
                "ja": "いくらですか？",
                "en": "how much is it?"
            }
        }

    def translate(self, text, target):
        key = (text or "").lower().strip().replace("?", "")
        target = (target or "en").lower().strip()

        if target not in ["en", "fr", "ja"]:
            return "I only know English, French and Japanese for now."

        if key in self.phrases:
            return self.phrases[key][target]

        return "I do not know this phrase yet. Add it later to the phrasebook."
