from robot.brain import RobotBrain


def main():
    bot = RobotBrain()
    print("NekoTrip console demo")
    print(bot.face(), bot.shoulder_idle())
    print("Type 'pet', 'calm', 'sleepy' or 'quit'.")

    while True:
        command = input("> ").strip().lower()
        if command == "quit":
            break
        if command == "pet":
            print(bot.react_to_petting())
        elif command in {"calm", "happy", "sleepy"}:
            print(bot.set_mood(command))
        else:
            print("Unknown command.")
        print(bot.face())


if __name__ == "__main__":
    main()
