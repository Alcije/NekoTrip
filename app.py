import hmac
import os
from pathlib import Path
import secrets

from flask import Flask, abort, jsonify, render_template, request, session

from robot.brain import RobotBrain
from robot.mood import VALID_MOODS
from robot.phrasebook import SUPPORTED_LANGUAGES

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def _get_csrf_token() -> str:
    token = session.get("csrf_token")
    if not isinstance(token, str) or len(token) < 32:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def _verify_csrf() -> None:
    expected = session.get("csrf_token", "")
    provided = request.form.get("csrf_token", "")
    if not expected or not provided or not hmac.compare_digest(expected, provided):
        abort(403)


def create_app(journal_path: Path | None = None) -> Flask:
    app = Flask(__name__)
    app.secret_key = os.environ.get("NEKOTRIP_SECRET_KEY") or secrets.token_hex(32)
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=16 * 1024,
    )

    target_journal = journal_path if journal_path is not None else (DATA_DIR / "journal.json")
    bot = RobotBrain(journal_path=target_journal, data_dir=DATA_DIR)

    @app.after_request
    def add_security_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
            "font-src 'none'; connect-src 'self'; object-src 'none'; base-uri 'none'; "
            "form-action 'self'; frame-ancestors 'none'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=(), usb=()"
        return response

    @app.route("/", methods=["GET", "POST"])
    def index():
        message = "NekoTrip is waiting quietly."
        translation_result = ""
        support_result = ""

        if request.method == "POST":
            _verify_csrf()
            action = request.form.get("action", "")
            if action == "pet":
                message = bot.react_to_petting()
            elif action == "touch":
                message = bot.hardware.trigger_touch()
            elif action == "journal":
                message = bot.add_journal_note(request.form.get("note", ""))
            elif action == "journal_delete":
                try:
                    idx = int(request.form.get("index", "-1"))
                except ValueError:
                    idx = -1
                message = bot.delete_journal_note(idx)
            elif action == "journal_clear":
                message = bot.clear_journal()
            elif action == "support":
                support_result = bot.give_support(request.form.get("feeling", ""))
                message = support_result
            elif action == "translate":
                translation_result = bot.translate(
                    request.form.get("text", ""),
                    request.form.get("target", "en"),
                )
                message = f"Phrasebook: {translation_result}"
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

        return render_template(
            "index.html",
            csrf_token=_get_csrf_token(),
            mood=bot.mood,
            valid_moods=VALID_MOODS,
            face=bot.face(),
            message=message,
            translation_result=translation_result,
            support_result=support_result,
            languages=SUPPORTED_LANGUAGES,
            quick_phrases=bot.phrasebook.quick_phrases(),
            journal=bot.journal,
            hardware=bot.hardware.snapshot(),
            features=bot.hardware.feature_matrix(),
        )

    @app.route("/api/status", methods=["GET"])
    def status():
        return jsonify(bot.status_snapshot())

    return app


if __name__ == "__main__":
    create_app().run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", "5000")),
        debug=False,
    )
