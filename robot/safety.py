"""Support messages and emergency confirmation flow for NekoTrip."""

from datetime import datetime

MAX_REASON_LENGTH = 200


class SafetyCompanion:
    """Handles calm check-in prompts and explicit confirmation for emergency demos."""

    def __init__(self) -> None:
        self.last_emergency_check: dict[str, str] | None = None

    def give_support(self, feeling: str) -> str:
        cleaned = (feeling or "").strip().lower()
        if not cleaned:
            return "Tell NekoTrip how you are feeling."
        if any(word in cleaned for word in ("tired", "fatigu", "exhaust", "sleepy")):
            return "Rest is valid. Find a safe seat, drink some water, and take a short break before moving on."
        if any(word in cleaned for word in ("lost", "perdu", "anxious", "stress", "overwhelmed")):
            return "Take a slow breath. Stop in a visible place, check offline landmarks or your phrasebook, and take one small step."
        return "Take a breath. You can pause, check your surroundings, and decide on the next small step."

    def emergency_flow(self, reason: str, confirmed: bool) -> str:
        if not confirmed:
            return "Emergency action cancelled."
        cleaned_reason = (reason or "").strip()[:MAX_REASON_LENGTH]
        if not cleaned_reason:
            return "Add a short reason before confirming."
        self.last_emergency_check = {
            "time": datetime.now().isoformat(timespec="seconds"),
            "reason": cleaned_reason,
        }
        return "Emergency request prepared. This demo does not contact emergency services."
