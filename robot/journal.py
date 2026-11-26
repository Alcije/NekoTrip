"""Travel journal storage for NekoTrip with bounded local persistence."""

from datetime import datetime
import json
from pathlib import Path

MAX_NOTE_LENGTH = 500
MAX_ENTRIES = 200


class TravelJournal:
    """Stores session notes and optionally persists them to a vetted local JSON file."""

    def __init__(self, storage_path: Path | None = None, base_dir: Path | None = None) -> None:
        self._storage_path: Path | None = None
        if storage_path is not None:
            resolved = storage_path.resolve()
            if base_dir is not None:
                allowed_root = base_dir.resolve()
                if allowed_root not in resolved.parents and resolved != allowed_root:
                    raise ValueError("Journal storage path must stay inside the data directory.")
            self._storage_path = resolved
        self.entries: list[dict[str, str]] = self._load()

    def _load(self) -> list[dict[str, str]]:
        if self._storage_path is None or not self._storage_path.exists():
            return []
        try:
            raw = json.loads(self._storage_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return []
        if not isinstance(raw, list):
            return []
        valid: list[dict[str, str]] = []
        for item in raw[:MAX_ENTRIES]:
            if (
                isinstance(item, dict)
                and isinstance(item.get("time"), str)
                and isinstance(item.get("text"), str)
            ):
                valid.append({"time": item["time"], "text": item["text"][:MAX_NOTE_LENGTH]})
        return valid

    def _save(self) -> None:
        if self._storage_path is None:
            return
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        self._storage_path.write_text(
            json.dumps(self.entries, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def add(self, note: str) -> str:
        cleaned = (note or "").strip()
        if not cleaned:
            return "Write something before saving the note."
        if len(cleaned) > MAX_NOTE_LENGTH:
            return f"Note is too long (maximum {MAX_NOTE_LENGTH} characters)."
        if len(self.entries) >= MAX_ENTRIES:
            self.entries.pop(0)
        self.entries.append(
            {
                "time": datetime.now().isoformat(timespec="seconds"),
                "text": cleaned,
            }
        )
        self._save()
        if self._storage_path is not None:
            return "Journal note saved locally."
        return "Journal note saved for this session."

    def delete(self, index: int) -> str:
        if index < 0 or index >= len(self.entries):
            return "Journal entry not found."
        self.entries.pop(index)
        self._save()
        return "Journal entry deleted."

    def clear(self) -> str:
        self.entries.clear()
        self._save()
        return "Journal cleared."
