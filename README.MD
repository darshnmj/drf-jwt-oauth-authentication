# DRF JWT OAuth Authentication

A full-stack authentication system built using Django REST Framework and React (Vite). This project demonstrates common authentication features, including JWT authentication, email OTP verification, and Google OAuth 2.0 login.

## Features

- User registration and login
- JWT access and refresh tokens
- Email OTP verification
- OTP expiration and resend functionality
- Logout with refresh token blacklisting
- Google OAuth 2.0 sign-in
- React frontend with navigation between authentication pages
- Django REST Framework backend


## Tech Stack

**Frontend**
- React
- Vite
- React Router
- JavaScript

**Backend**
- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite

**Authentication**
- JWT access and refresh tokens
- Email OTP verification
- Google OAuth 2.0

## Project Structure

```text
drf-jwt-oauth-authentication/
├── backend/
│   ├── accounts/
│   ├── config/
│   ├── manage.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   └── .env
├── .gitignore
└── README.md
```

*Note: The directory names above are illustrative. Check the actual Django configuration folder name in your project.*

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/drf-jwt-oauth-authentication.git
cd drf-jwt-oauth-authentication
```

### 2. Set Up the Backend

Open a terminal:

```bash
cd backend
python -m venv env
```

Activate the virtual environment on Windows:

```powershell
.\env\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the backend folder and add the environment variables required by your Django settings. Use placeholder values until you configure your own credentials.

Run migrations:

```bash
python manage.py migrate
```

Start the backend:

```bash
python manage.py runserver
```

### 3. Set Up the Frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your terminal.

## Environment Variables

Create your own `.env` files locally.

- **Backend:** Django secret key, email configuration, and other settings used by your backend.
- **Frontend:** Only browser-safe configuration, such as a Google OAuth client ID, if required.

Never commit real passwords, secret keys, email app passwords, or private OAuth credentials.

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/api/register/` | Register a user |
| `/api/token/` | Obtain JWT tokens |
| `/api/token/refresh/` | Refresh an access token |

Additional endpoints handle OTP verification, OTP resend, logout, protected access, and other authentication features implemented in the project.

## Learning Objectives

- Building REST APIs with Django REST Framework
- Integrating React with Django
- Understanding JWT authentication
- Implementing email verification
- Integrating Google OAuth 2.0
- Managing environment variables and basic security

## Status

Developed as a learning and portfolio project to practise full-stack authentication.

## License

No license has been specified yet.