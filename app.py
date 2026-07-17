import os

from flask import Flask, render_template, request

from robot.brain import RobotBrain


def create_app():
    app = Flask(__name__)
    bot = RobotBrain()

    @app.route("/", methods=["GET", "POST"])
    def index():
        message = "NekoTrip is waiting quietly."
        if request.method == "POST":
            action = request.form.get("action", "")
            if action == "pet":
                message = bot.react_to_petting()
            elif action == "journal":
                message = bot.add_journal_note(request.form.get("note", "").strip())
            elif action == "support":
                message = bot.give_support(request.form.get("feeling", "").strip())
            elif action == "translate":
                message = bot.translate(request.form.get("text", ""), request.form.get("target", "en"))
            elif action == "mood":
                message = bot.set_mood(request.form.get("mood", "calm"))
            elif action == "shoulder":
                message = bot.shoulder_idle()
            elif action == "photo":
                message = bot.take_photo()
            elif action == "emergency":
                message = bot.emergency_flow(
                    request.form.get("reason", ""),
                    request.form.get("confirm") == "yes",
                )
        return render_template("index.html", mood=bot.mood, face=bot.face(), message=message)

    return app


if __name__ == "__main__":
    create_app().run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", "5000")),
        debug=False,
    )
