from robot.brain import RobotBrain


def test_petting_changes_mood():
    bot = RobotBrain()
    bot.react_to_petting()
    assert bot.mood == "happy"


def test_empty_journal_note_is_rejected():
    bot = RobotBrain()
    assert "Write something" in bot.add_journal_note("")


def test_emergency_requires_confirmation():
    bot = RobotBrain()
    assert bot.emergency_flow("lost", False) == "Emergency action cancelled."
