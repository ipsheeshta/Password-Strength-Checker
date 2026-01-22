from flask import Flask, render_template, request
import string

app = Flask(__name__, template_folder="../templates", static_folder="../static")
def check_pwd_web(password):
    strength = 0
    lower_count = upper_count = num_count = ws_count = sc_count = 0

    for char in password:
        if char in string.ascii_lowercase:
            lower_count += 1
        elif char in string.ascii_uppercase:
            upper_count += 1
        elif char in string.digits:
            num_count += 1
        elif char == " ":
            ws_count += 1
        else:
            sc_count += 1

    if lower_count >= 1:
        strength += 1
    if upper_count >= 1:
        strength += 1
    if num_count >= 1:
        strength += 1
    if ws_count >= 1:
        strength += 1
    if sc_count >= 1:
        strength += 1

    if strength <=1:
        remarks = "Password is too weak"
        color = "red"
    elif 1 < strength <= 4:
        remarks = "Not too Strong, can be stronger"
        color = "orange"
    elif strength == 5:
        remarks = "Strong enough!"
        color = "green"
    else:
        remarks = "Super Strong password, good job!!!"
        color = "green"

    return strength, remarks, color


@app.route("/", methods=["GET", "POST"])
def index():
    strength = ""
    remarks = ""
    color = ""

    if request.method == "POST":
        password = request.form["password"]
        strength, remarks, color = check_pwd_web(password)

    return render_template(
        "index.html",
        strength=strength,
        remarks=remarks,
        color=color
    )


if __name__ == "__main__":
    app.run(debug=True)