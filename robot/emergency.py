from datetime import datetime
from pathlib import Path


class EmergencyHelper:
    def __init__(self, config):
        self.contact = config.get("emergency_contact", "not configured")
        self.log = Path("data/emergency_log.txt")
        self.log.parent.mkdir(exist_ok=True)

    def prepare_alert(self, reason, confirmed=False):
        if not reason:
            return "Please write what happened first."

        if not confirmed:
            return (
                "Emergency mode prepared, but not sent. "
                "Confirm only if there is real danger. If you are in immediate danger, call local emergency services now."
            )

        line = f"{datetime.now().isoformat(timespec='seconds')} | contact={self.contact} | reason={reason}\n"
        self.log.write_text(self.log.read_text(encoding="utf-8") + line if self.log.exists() else line, encoding="utf-8")
        return (
            f"Emergency alert prepared for {self.contact}. "
            "This prototype only logs the alert. Real calling/SMS must be added safely."
        )
