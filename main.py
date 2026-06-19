from robot.brain import RobotBrain


def main():
    bot = RobotBrain()
    print("NekoTrip is awake. Type 'help' to see commands.")

    while True:
        command = input("\n> ").strip()

        if command == "quit":
            print("NekoTrip curls up and goes to sleep. Bye!")
            break
        elif command == "help":
            print("Commands: mood, pet, translate, photo, journal, support, emergency, shoulder, quit")
        elif command == "mood":
            print(bot.describe_mood())
        elif command == "pet":
            print(bot.react_to_petting())
        elif command == "translate":
            text = input("Phrase: ")
            target = input("Target language (en/fr/ja): ")
            print(bot.translate(text, target))
        elif command == "photo":
            print(bot.take_photo())
        elif command == "journal":
            note = input("Journal note: ")
            print(bot.add_journal_note(note))
        elif command == "support":
            feeling = input("How do you feel? ")
            print(bot.give_support(feeling))
        elif command == "emergency":
            reason = input("What happened? ")
            confirm = input("Type YES to prepare an emergency alert: ")
            print(bot.emergency_flow(reason, confirm == "YES"))
        elif command == "shoulder":
            print(bot.shoulder_idle())
        else:
            print("I did not understand, but I am still here with you.")


if __name__ == "__main__":
    main()
