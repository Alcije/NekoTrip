from robot.brain import RobotBrain


def main() -> None:
    bot = RobotBrain()
    print("NekoTrip console demo")
    print(bot.face(), bot.shoulder_idle())
    print("Commands: 'pet', 'calm', 'happy', 'sleepy', 'alert', 'translate', 'journal', 'support', 'status', 'quit'")

    while True:
        try:
            command = input("> ").strip().lower()
        except EOFError:
            break
        if command == "quit":
            break
        if command == "pet":
            print(bot.react_to_petting())
        elif command in {"calm", "happy", "sleepy", "alert"}:
            print(bot.set_mood(command))
        elif command == "translate":
            phrase = input("Phrase: ")
            target = input("Target (en/fr/sr/ru/de/ja): ").strip().lower()
            print(bot.translate(phrase, target))
        elif command == "journal":
            note = input("Journal note: ")
            print(bot.add_journal_note(note))
        elif command == "support":
            feeling = input("How are you feeling? ")
            print(bot.give_support(feeling))
        elif command == "status":
            print(bot.status_snapshot())
        else:
            print("Unknown command.")
        print(bot.face())


if __name__ == "__main__":
    main()
