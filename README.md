# UniLink


## Team Members
- Benjamin Leznoff


## Project Overview
UniLink is a web-based helpdesk designed for student organizations. It allows organizations to receive, organize, and manage tickets submitted by students through their own unique submission URL.


Students are able to submit questions without needing to create an account and receive their own tracking link to track on their ticket. Organizations can create accounts and log in to manage tickets through their own private dashboard.


## Tech Stack
- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python, Flask
- **Data Storage**: JSON
- **Authentication**: Flask sessions and Werkzeug password hashing


## Features
- Organization registration and login
- Secure password hashing
- Private organization dashboards
- Unique public submission links
- Ticket submissions without needing an account
- Email and SMS contact preferences
- Server-side form validation
- Secure ticket tracking
- Ticket status management
- Search and filter tickets
- Sort tickets by date
- Expandable ticket details
- Ticket deletion
- JSON-based data storage


## Setup and Run Instructions
### Prerequisites
- Python 3 installed.
- A terminal such as PowerShell
- Git installed (Optional)


### 1. Clone the repository
- Run: 
```bash
git clone YOUR_GITHUB_REPOSITORY_URL 
cd UniLink
```
Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of the GitHub repository.

Alternatively, download the repository as a ZIP file from GitHub and extract it.

### 2. Create a Virtual Environment
```bash
python -m venv venv
```


### 3. Activate the Virtual Environment
**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```


### 4. Install Dependencies
```bash
pip install -r requirements.txt
```


### 5. Configure the Flask Secret Key
UniLink requires a secret key to protect user sessions.

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set the environment variable in Windows PowerShell:

```powershell
setx SECRET_KEY "YOUR_GENERATED_SECRET_KEY"
```

Replace `YOUR_GENERATED_SECRET_KEY` with the generated value.

**Important:** Close and reopen the terminal after setting the environment variable.


### 6. Run the Application
```bash
python app.py
```

Open a browser and navigate to:

http://127.0.0.1:5000


## Data Storage
UniLink uses JSON files to store organization accounts and submitted tickets.

The repository includes example data files:

- `data/users.example.json`
- `data/tickets.example.json`

The application uses local `data/users.json` and `data/tickets.json` files for actual data. These files are excluded from Git to prevent personal information and test data from being committed.

## Live Application
The application is deployed at: 
[TBD]

## Security
- Passwords are hashed 
- Flask sessions use a secret key
- Dashboard routes require authentication
- Organizations can only access their own tickets
- Ticket tracking links use unpredictable tokens
- Forms are validated on the server

## Future Improvements
- Automatic email and SMS notifications
- Organization dashboard customization
- QR code generation for submission links
- Additional dashboard analytics

why is git required? How can I put this website online?