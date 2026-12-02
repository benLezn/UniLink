from flask import Flask, render_template, request
import json, os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Location of the users.json file
USERS_FILE = os.path.join(app.root_path, "data", "users.json")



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

        # Read existing users
        users = read_users()

        # Check if the email is already registered
        for user in users:
            if user["email"] == email.lower():
                return render_template("register.html", message="This email is already registered.")

        # Create the new user account
        new_user = {
            "organization": organization,
             "email": email.lower(),
             "password": generate_password_hash(password)
        }

        # Add the new account to the users list
        users.append(new_user)

        # Save the updated users list
        save_users(users)

        return render_template("register.html", success="Account created successfully!")
    return render_template("register.html")

# Read registered users from the JSON file
def read_users():

    with open(USERS_FILE, "r") as file:
        users = json.load(file)

    return users

# Save registered users to the JSON file
def save_users(users):

    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)




if __name__ == "__main__":
    app.run(debug=True)
