import json
from pathlib import Path
from datetime import datetime


class TravelJournal:
    def __init__(self):
        self.path = Path("data/journal.json")
        self.path.parent.mkdir(exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def add(self, note, mood="calm"):
        entries = json.loads(self.path.read_text(encoding="utf-8"))
        entries.append({
            "date": datetime.now().isoformat(timespec="seconds"),
            "mood": mood,
            "note": note
        })
        self.path.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")

    def last_entries(self, limit=5):
        entries = json.loads(self.path.read_text(encoding="utf-8"))
        return entries[-limit:]
