
from flask import Flask, render_template, request, redirect, url_for
import os
from datetime import datetime

app = Flask(__name__)

NOTES_FILE = "notes.txt"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        return f.readlines()

def save_note(text):
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {text}\n")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        note = request.form.get("note")
        if note:
            save_note(note)
        return redirect(url_for("index"))

    notes = load_notes()[::-1]
    return render_template("index.html", notes=notes)

if __name__ == "__main__":
    app.run(debug=True)
