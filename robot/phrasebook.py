"""Offline multilingual phrasebook for NekoTrip."""

SUPPORTED_LANGUAGES = {
    "en": "English",
    "fr": "French",
    "sr": "Serbian",
    "ru": "Russian",
    "de": "German",
    "ja": "Japanese",
}

# Canonical travel concepts mapped across the six supported languages.
CONCEPT_TABLE = (
    {
        "key": "hello",
        "en": "hello",
        "fr": "bonjour",
        "sr": "zdravo",
        "ru": "привет",
        "de": "hallo",
        "ja": "こんにちは",
    },
    {
        "key": "thank_you",
        "en": "thank you",
        "fr": "merci",
        "sr": "hvala",
        "ru": "спасибо",
        "de": "danke",
        "ja": "ありがとう",
    },
    {
        "key": "excuse_me",
        "en": "excuse me",
        "fr": "excusez-moi",
        "sr": "izvinite",
        "ru": "извините",
        "de": "entschuldigung",
        "ja": "すみません",
    },
    {
        "key": "help",
        "en": "i need help",
        "fr": "j'ai besoin d'aide",
        "sr": "treba mi pomoc",
        "ru": "мне нужна помощь",
        "de": "ich brauche hilfe",
        "ja": "助けてください",
    },
    {
        "key": "water",
        "en": "water please",
        "fr": "de l'eau s'il vous plait",
        "sr": "vode molim",
        "ru": "воды пожалуйста",
        "de": "wasser bitte",
        "ja": "お水をください",
    },
    {
        "key": "station",
        "en": "where is the train station",
        "fr": "ou est la gare",
        "sr": "gde je zeleznicka stanica",
        "ru": "где вокзал",
        "de": "wo ist der bahnhof",
        "ja": "駅はどこですか",
    },
    {
        "key": "lost",
        "en": "i am lost",
        "fr": "je suis perdu",
        "sr": "izgubio sam se",
        "ru": "я заблудился",
        "de": "ich habe mich verlaufen",
        "ja": "道に迷いました",
    },
    {
        "key": "yes",
        "en": "yes",
        "fr": "oui",
        "sr": "da",
        "ru": "да",
        "de": "ja",
        "ja": "はい",
    },
    {
        "key": "no",
        "en": "no",
        "fr": "non",
        "sr": "ne",
        "ru": "нет",
        "de": "nein",
        "ja": "いいえ",
    },
)

MAX_PHRASE_LENGTH = 120


class OfflinePhrasebook:
    """Provides local dictionary lookups with zero network dependencies."""

    def __init__(self) -> None:
        self._lookup: dict[tuple[str, str], str] = {}
        for entry in CONCEPT_TABLE:
            variants = [
                value.strip().lower()
                for lang, value in entry.items()
                if lang != "key"
            ]
            for source_text in variants:
                for target_lang in SUPPORTED_LANGUAGES:
                    self._lookup[(source_text, target_lang)] = entry[target_lang]

    def translate(self, text: str, target: str) -> str:
        cleaned = (text or "").strip().lower()[:MAX_PHRASE_LENGTH]
        if not cleaned:
            return "Enter a phrase to translate."
        if target not in SUPPORTED_LANGUAGES:
            return "Unsupported target language."
        return self._lookup.get(
            (cleaned, target),
            "Phrase not available in the offline demo yet.",
        )

    def quick_phrases(self) -> list[str]:
        return [entry["fr"] for entry in CONCEPT_TABLE[:6]]
