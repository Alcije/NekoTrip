from pathlib import Path
import tempfile
import unittest

from robot.brain import RobotBrain
from robot.journal import MAX_NOTE_LENGTH


class NekoTripTests(unittest.TestCase):
    def test_petting_changes_mood_and_touch_count(self):
        bot = RobotBrain()
        msg = bot.react_to_petting()
        self.assertEqual(bot.mood, "happy")
        self.assertIn("purrs", msg)
        self.assertEqual(bot.hardware.state.touch_count, 1)

    def test_mood_validation(self):
        bot = RobotBrain()
        self.assertEqual(bot.set_mood("alert"), "Mood changed to alert.")
        self.assertEqual(bot.face(), "(=⊙ω⊙=)")
        self.assertEqual(bot.set_mood("invalid"), "Unknown mood.")

    def test_multilingual_offline_phrasebook(self):
        bot = RobotBrain()
        self.assertEqual(bot.translate("bonjour", "en"), "hello")
        self.assertEqual(bot.translate("hello", "fr"), "bonjour")
        self.assertEqual(bot.translate("merci", "ja"), "ありがとう")
        self.assertEqual(bot.translate("thank you", "sr"), "hvala")
        self.assertEqual(bot.translate("thank you", "ru"), "спасибо")
        self.assertEqual(bot.translate("thank you", "de"), "danke")
        self.assertEqual(bot.translate("", "en"), "Enter a phrase to translate.")

    def test_journal_validation_persistence_and_delete(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir)
            journal_file = data_dir / "journal.json"
            bot = RobotBrain(journal_path=journal_file, data_dir=data_dir)
            self.assertIn("Write something", bot.add_journal_note("   "))
            self.assertIn("too long", bot.add_journal_note("a" * (MAX_NOTE_LENGTH + 1)))
            self.assertIn("saved locally", bot.add_journal_note("Arrived in Tokyo"))
            self.assertEqual(len(bot.journal), 1)

            reloaded = RobotBrain(journal_path=journal_file, data_dir=data_dir)
            self.assertEqual(len(reloaded.journal), 1)
            self.assertEqual(reloaded.journal[0]["text"], "Arrived in Tokyo")

            self.assertEqual(reloaded.delete_journal_note(0), "Journal entry deleted.")
            self.assertEqual(len(reloaded.journal), 0)

    def test_journal_blocks_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir) / "data"
            outside = Path(tmpdir) / "outside.json"
            with self.assertRaises(ValueError):
                RobotBrain(journal_path=outside, data_dir=data_dir)

    def test_emergency_requires_confirmation_and_reason(self):
        bot = RobotBrain()
        self.assertEqual(bot.emergency_flow("lost", False), "Emergency action cancelled.")
        self.assertEqual(bot.emergency_flow("  ", True), "Add a short reason before confirming.")
        result = bot.emergency_flow("missed last train", True)
        self.assertIn("does not contact emergency services", result)
        self.assertEqual(bot.mood, "alert")

    def test_status_snapshot_and_feature_tiers(self):
        bot = RobotBrain()
        snap = bot.status_snapshot()
        self.assertEqual(snap["service"], "nekotrip")
        self.assertIn("implemented", snap["features"])
        self.assertIn("simulated", snap["features"])
        self.assertIn("planned", snap["features"])


if __name__ == "__main__":
    unittest.main()
