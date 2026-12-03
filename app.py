from flask import Flask, render_template, request, redirect, session, url_for
import json, os, re, secrets
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)

# Get the secret key from the environment variables
app.secret_key = os.environ.get("SECRET_KEY")

# Make sure a secret key is configured
if not app.secret_key:
    raise RuntimeError("SECRET_KEY environment variable is not set.")

# Location of the users.json file
USERS_FILE = os.path.join(app.root_path, "data", "users.json")

# Location of the tickets JSON file
TICKETS_FILE = os.path.join(app.root_path, "data", "tickets.json")


# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# Validate registration information
def validate_registration(organization, email, password, confirm_password, users):

    # Check if any fields are empty
    if not organization or not email or not password or not confirm_password:
        return "Please fill in all fields."

    # Check if passwords match
    if password != confirm_password:
        return "Passwords do not match."

    # Check if the email is already registered
    for user in users:
        if user["email"].lower() == email.lower():
            return "This email is already registered."

    return None

# Add slugs to existing organizations that do not have one
def update_missing_slugs(users):

    updated = False

    for user in users:
        if not user.get("slug"):
            user["slug"] = generate_unique_slug(user["organization"], users)
            updated = True

    if updated:
        save_users(users)

# Registration page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        organization = request.form.get("organization", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Read existing users
        users = read_users()

        # Update existing organizations with missing slugs
        update_missing_slugs(users)

        # Validate registration information
        error = validate_registration(
            organization, email, password, confirm_password, users
        )

        if error:
            return render_template("register.html", message=error)

        # Create the new user account
        new_user = {
            "organization": organization,
            "email": email,
            "password": generate_password_hash(password),
            "slug": generate_unique_slug(organization, users)
        }

        # Save the new account
        users.append(new_user)
        save_users(users)

        # Automatically log in the new organization
        session.clear()
        session["email"] = email

        # Redirect to the organization dashboard
        return redirect(url_for("dashboard"))

    return render_template("register.html")

# Read registered users from the JSON file
def read_users():

    # Create the file if it does not exist
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as file:
            json.dump([], file)

    with open(USERS_FILE, "r") as file:
        users = json.load(file)

    return users

# Save registered users to the JSON file
def save_users(users):

    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)

# Generate a unique URL slug for an organization
def generate_unique_slug(organization, users):

    # Convert the organization name into a URL-friendly format
    base_slug = organization.lower()
    base_slug = re.sub(r"[^a-z0-9]+", "-", base_slug)
    base_slug = base_slug.strip("-")

    # Use a default name if the slug is empty
    if not base_slug:
        base_slug = "organization"

    # Collect existing organization slugs
    existing_slugs = []

    for user in users:
        if user.get("slug"):
            existing_slugs.append(user["slug"])

    # Make sure the new slug is unique
    slug = base_slug
    counter = 2

    while slug in existing_slugs:
        slug = base_slug + "-" + str(counter)
        counter += 1

    return slug

# Read submitted tickets from the JSON file
def read_tickets():

    # Create the file if it does not exist
    os.makedirs(os.path.dirname(TICKETS_FILE), exist_ok=True)
    if not os.path.exists(TICKETS_FILE):
        with open(TICKETS_FILE, "w") as file:
            json.dump([], file)

    with open(TICKETS_FILE, "r") as file:
        tickets = json.load(file)

    return tickets

# Save submitted tickets to the JSON file
def save_tickets(tickets):

    with open(TICKETS_FILE, "w") as file:
        json.dump(tickets, file, indent=4)

# Submit a student question
@app.route("/submit/<organization_slug>", methods=["GET", "POST"])
def submit_ticket(organization_slug):

    # Read registered organizations
    users = read_users()

    # Find the organization using its URL slug
    selected_organization = None

    for user in users:
        if user.get("slug") == organization_slug:
            selected_organization = user
            break

    # Check if the organization exists
    if selected_organization is None:
        return render_template("404.html"), 404

    if request.method == "POST":

        subject = request.form.get("subject", "").strip()
        other_subject = request.form.get("other_subject", "").strip()
        message = request.form.get("message", "").strip()

        # Get the preferred response method and contact information
        contact_method = request.form.get("contact_method", "").strip()
        contact_email = request.form.get("contact_email", "").strip()
        contact_phone = request.form.get("contact_phone", "").strip()

        # Use the manually entered subject if Other was selected
        if subject == "Other":
            subject = other_subject

        # Check if any required fields are empty
        if not subject or not message or not contact_method:
            return render_template(
                "submit_ticket.html",
                organization=selected_organization,
                message="Please fill in all required fields."
            )

        # Validate the email address
        if contact_method == "email":

            if not re.fullmatch(r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+", contact_email):
                return render_template(
                    "submit_ticket.html",
                    organization=selected_organization,
                    message="Please enter a valid email address."
                )

            contact = contact_email

        # Validate the phone number
        elif contact_method == "sms":

            # Keep only the digits for checking the phone number length
            digits = re.sub(r"\D", "", contact_phone)

            # Check the phone number format and length
            if (not re.fullmatch(r"\+?[0-9\s().-]+", contact_phone)
                or len(digits) not in (10, 11)
                or (len(digits) == 11 and not digits.startswith("1"))):

                return render_template(
                    "submit_ticket.html",
                    organization=selected_organization,
                    message="Please enter a valid phone number."
                )

            contact = contact_phone

        else:
            return render_template(
                "submit_ticket.html",
                organization=selected_organization,
                message="Please select a valid response method."
            )

        # Read existing tickets
        tickets = read_tickets()
        
        # Generate a unique tracking token
        tracking_token = secrets.token_urlsafe(32)

        # Create the new ticket
        new_ticket = {
            "id": max((ticket["id"] for ticket in tickets), default=0) + 1,
            "tracking_token": tracking_token,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "organization_email": selected_organization["email"],
            "organization": selected_organization["organization"],
            "subject": subject,
            "message": message,
            "status": "Open",
            "contact_method": contact_method,
            "contact": contact,
        }

        # Add and save the ticket
        tickets.append(new_ticket)
        save_tickets(tickets)

        return render_template(
            "submit_ticket.html",
            organization=selected_organization,
            success="Your question was submitted successfully!",
            ticket_id=new_ticket["id"],
            tracking_url=url_for(
                "track_ticket",
                tracking_token=tracking_token,
                _external=True
            )
        )

    return render_template(
        "submit_ticket.html",
        organization=selected_organization
    )

# Student ticket tracking page
@app.route("/track/<tracking_token>")
def track_ticket(tracking_token):

    # Read all tickets
    tickets = read_tickets()

    # Find the ticket using its tracking token
    for ticket in tickets:

        if ticket.get("tracking_token") == tracking_token:

            return render_template(
                "track_ticket.html",
                ticket=ticket
            )

    # Show the 404 page if the token is invalid
    return render_template("404.html"), 404

# Login page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Check if any fields are empty
        if not email or not password:
            return render_template("login.html", message="Please fill in all fields.")

        # Read existing users
        users = read_users()

        # Check the login credentials
        for user in users:

            if user["email"] == email:

                if check_password_hash(user["password"], password):

                    # Store the user's email in the session
                    session.clear()
                    session["email"] = email

                    return redirect(url_for("dashboard"))

        # Display an error if the credentials are incorrect
        return render_template("login.html", message="Incorrect email or password.")

    return render_template("login.html")

# Logout
@app.route("/logout")
def logout():

    # Clear the user's session
    session.clear()

    # Redirect to the homepage
    return redirect(url_for("home"))

# Organization dashboard
@app.route("/dashboard")
def dashboard():

    # Check if the user is logged in
    if "email" not in session:
        return redirect(url_for("login"))

    # Find the logged-in user's account
    users = read_users()

    for user in users:

        if user["email"] == session["email"]:

            # Read all submitted tickets
            tickets = read_tickets()

            # Keep only tickets belonging to this organization
            organization_tickets = []

            for ticket in tickets:
                if ticket["organization_email"] == user["email"]:
                    organization_tickets.append(ticket)

            return render_template(
                "dashboard.html",
                organization=user["organization"],
                tickets=organization_tickets,
                submission_url=url_for(
                    "submit_ticket",
                    organization_slug=user["slug"],
                    _external=True
                ),
                total_tickets=len(organization_tickets),
                open_tickets=sum(
                    1 for ticket in organization_tickets
                    if ticket["status"] == "Open"
                ),
                in_progress_tickets=sum(
                    1 for ticket in organization_tickets
                    if ticket["status"] == "In Progress"
                ),
                resolved_tickets=sum(
                    1 for ticket in organization_tickets
                    if ticket["status"] == "Resolved"
                )
            )

    # If the account cannot be found, log the user out
    session.clear()

    return redirect(url_for("login"))

# Update a ticket's status
@app.route("/update-ticket/<int:ticket_id>", methods=["POST"])
def update_ticket(ticket_id):

    # Check if the user is logged in
    if "email" not in session:
        return redirect(url_for("login"))

    # Read all tickets
    tickets = read_tickets()

    # Find the selected ticket
    for ticket in tickets:

        if ticket["id"] == ticket_id:

            # Make sure the ticket belongs to this organization
            if ticket["organization_email"] != session["email"]:
                return "Unauthorized", 403

            # Get the new status
            new_status = request.form.get("status", "")

            # Only allow these three statuses
            if new_status in ["Open", "In Progress", "Resolved"]:
                ticket["status"] = new_status
                save_tickets(tickets)

            break

    # Return to the dashboard
    return redirect(url_for("dashboard"))

# Delete a submitted ticket
@app.route("/delete-ticket/<int:ticket_id>", methods=["POST"])
def delete_ticket(ticket_id):

    # Check if the user is logged in
    if "email" not in session:
        return redirect(url_for("login"))

    # Read all tickets
    tickets = read_tickets()

    # Find the selected ticket
    for ticket in tickets:

        if ticket["id"] == ticket_id:

            # Make sure the ticket belongs to this organization
            if ticket["organization_email"] != session["email"]:
                return "Unauthorized", 403

            # Remove the ticket
            tickets.remove(ticket)

            # Save the updated ticket list
            save_tickets(tickets)

            break

    # Return to the dashboard
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run()
