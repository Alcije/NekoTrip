from flask import Flask, render_template, request, redirect, url_for
from robot.brain import RobotBrain

app = Flask(__name__)
bot = RobotBrain()


@app.route("/", methods=["GET", "POST"])
def index():
    message = "NekoTrip is waiting quietly."

    if request.method == "POST":
        action = request.form.get("action")

        if action == "pet":
            message = bot.react_to_petting()
        elif action == "photo":
            message = bot.take_photo()
        elif action == "journal":
            note = request.form.get("note", "").strip()
            message = bot.add_journal_note(note)
        elif action == "support":
            feeling = request.form.get("feeling", "").strip()
            message = bot.give_support(feeling)
        elif action == "translate":
            text = request.form.get("text", "")
            target = request.form.get("target", "en")
            message = bot.translate(text, target)
        elif action == "mood":
            mood = request.form.get("mood", "calm")
            message = bot.set_mood(mood)
        elif action == "shoulder":
            message = bot.shoulder_idle()
        elif action == "emergency":
            reason = request.form.get("reason", "")
            confirmed = request.form.get("confirm") == "yes"
            message = bot.emergency_flow(reason, confirmed)

    return render_template("index.html", mood=bot.mood, face=bot.face(), message=message)


if __name__ == "__main__":
    app.run(debug=True)
