from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 2
    else:
        feedback.append("Make it at least 8 characters long.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2
    else:
        feedback.append("Add special characters (!@#$ etc).")

    # Strength level
    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    elif score <= 7:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, feedback


@app.route("/", methods=["GET", "POST"])
def home():
    strength = ""
    feedback = []

    if request.method == "POST":
        password = request.form.get("password", "")
        strength, feedback = check_password(password)

    return render_template("index.html", strength=strength, feedback=feedback)


if __name__ == "__main__":
    app.run(debug=True)
