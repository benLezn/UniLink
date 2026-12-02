from flask import Flask, render_template, request
import json, os

app = Flask(__name__)


# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# Registration page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        organization = request.form.get("organization", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Check if any fields are empty
        if not organization or not email or not password or not confirm_password:
            return render_template("register.html", message="Please fill in all fields.")

        # Check if passwords match
        if password != confirm_password:
            return render_template("register.html", message="Passwords do not match.")

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)
