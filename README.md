# CircuitSage ⚡

**Full-Stack Electronics Circuit Troubleshooting Assistant**

CircuitSage is a full-stack web application built using Python, FastAPI, SQLite, and JavaScript. It allows users to register, authenticate, submit electronics-related questions, manage saved questions, and troubleshoot common circuit problems through a rule-based troubleshooting system.

## 📸 Screenshots

### 1. Authentication

![CircuitSage Authentication](screenshots/01-authentication.png)

### 2. Dashboard

![CircuitSage Dashboard](screenshots/02-dashboard-welcome.png)

### 3. Core Features

![CircuitSage Core Features](screenshots/03-core-features.png)

### 4. Troubleshooting Report

![CircuitSage Troubleshooting](screenshots/04-troubleshooting-report.png)

### 5. Question History

![CircuitSage Question History](screenshots/05-question-history.png)

### 6. API Documentation

![CircuitSage API Documentation](screenshots/06-api-documentation.png)

## 📌 Project Overview

| Metric | Value |
|---|---:|
| Python version used | 3.12.3 |
| Packages listed in requirements.txt | 9 |
| REST API endpoints | 9 |
| JWT access-token validity | 30 minutes |
| Supported troubleshooting categories | 8 |
| Automated tests | 30 |

## 🚀 Features

- **User Registration:** Create an account using a username, email, and password.
- **User Authentication:** Secure login using username or email.
- **Password Security:** Passwords are securely hashed using Argon2.
- **JWT Authentication:** Token-based authentication with a 30-minute expiration.
- **Question Management:** Submit, view, update, and delete electronics-related questions.
- **User Data Isolation:** Users can access and manage only their own saved questions.
- **Question History:** View previous questions with search and pagination.
- **Circuit Troubleshooting:** Receive rule-based troubleshooting reports for common electronics problems.
- **Input Validation:** Request validation with defined input length limits.
- **API Documentation:** Interactive API documentation through FastAPI Swagger UI.

## 🏗️ System Architecture

CircuitSage follows a layered architecture:

```text
        User
         |
         v
  Web Browser
 (HTML, CSS, JavaScript)
         |
         v
    FastAPI Backend
         |
         v
    SQLAlchemy ORM
         |
         v
    SQLite Database
```

The frontend communicates with the FastAPI backend through REST API requests. SQLAlchemy handles database operations, while SQLite stores user accounts and saved questions.

## 🛠️ Technologies Used

| Technology | Version / Purpose |
|---|---|
| Python | 3.12.3 |
| FastAPI | 0.165.0 |
| Uvicorn | 0.55.0 |
| SQLAlchemy | 2.1.9 |
| SQLite | Database |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality |
| pwdlib[argon2] | 0.4.2 |
| PyJWT | 2.15.1 |
| email-validator | 2.4.0 |
| python-dotenv | 1.2.4 |
| Pytest | 9.2.0 |
| HTTPX | 0.29.0 |

## 📂 Project Structure

```text
CircuitSage/
│
├── app/
│   ├── static/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── script.js
│   │
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── security.py
│   └── troubleshooting.py
│
├── tests/
│   ├── test_api.py
│   ├── test_auth.py
│   ├── test_database.py
│   ├── test_error_handling.py
│   └── test_security.py
│
├── screenshots/
│   ├── 01-authentication.png
│   ├── 02-dashboard-welcome.png
│   ├── 03-core-features.png
│   ├── 04-troubleshooting-report.png
│   ├── 05-question-history.png
│   └── 06-api-documentation.png
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔐 Security Implementation

CircuitSage implements several security measures:

- **Argon2 Password Hashing:** Passwords are hashed using the Argon2 password-hashing algorithm.
- **JWT Authentication:** JSON Web Tokens are used to authenticate protected API requests.
- **Token Expiration:** Access tokens expire after 30 minutes.
- **User Isolation:** Database queries restrict question access to the authenticated user.
- **Environment Variables:** The JWT secret key is configured through a local `.env` file.
- **Secret Validation:** The application refuses to start if `SECRET_KEY` is missing or empty.
- **Input Validation:** Request fields have defined length constraints.

**Important:** Never commit your `.env` file or expose your secret key publicly. The `.env.example` file is provided as a template and contains no actual secret.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sharonhoney05/CircuitSage.git
cd CircuitSage
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
py -m venv venv
```

**macOS / Linux:**

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

**Windows PowerShell:**

```powershell
py -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local `.env` file using the example.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Generate a secure secret key.

**Windows PowerShell:**

```powershell
py -c "import secrets; print(secrets.token_urlsafe(32))"
```

**macOS / Linux:**

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Open `.env` and replace the blank value with your generated secret:

```env
SECRET_KEY=your_generated_secret_key
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

### 7. Open the application

| Resource | URL |
|---|---|
| CircuitSage Dashboard | http://127.0.0.1:8000/ |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

## 📖 REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serve the frontend dashboard |
| GET | `/health` | Check application health |
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| POST | `/ask` | Submit an electronics question |
| GET | `/questions` | Retrieve the authenticated user's questions |
| PUT | `/questions/{question_id}` | Update a saved question |
| DELETE | `/questions/{question_id}` | Delete a saved question |
| POST | `/troubleshoot` | Generate a circuit troubleshooting report |

Protected endpoints require a valid JWT access token.

## 🔧 Supported Troubleshooting Categories

CircuitSage currently supports eight common electronics troubleshooting categories:

1. LED not glowing
2. LED glowing dimly
3. Circuit overheating
4. LED flickering
5. Circuit not powering on
6. Short circuit
7. Resistor overheating
8. Motor not rotating

The troubleshooting system provides possible causes, suggested solutions, and safety warnings where applicable.

## 📏 Input Validation and Limits

| Field | Validation |
|---|---|
| Username | 3–50 characters |
| Password | 8–128 characters |
| Question | 3–300 characters |
| Troubleshooting problem | 3–100 characters |
| Question history default limit | 10 |
| Question history maximum limit | 100 |

## 🧪 Testing

CircuitSage includes an automated test suite using Pytest and HTTPX.

Run the tests using:

```bash
python -m pytest -q
```

**Latest verified test results:**

- Total tests: 30
- Passed: 30
- Failed: 0

## ⚠️ Limitations

- Troubleshooting is rule-based and does not currently use a machine learning or large language model.
- The application currently uses SQLite as its database.
- The application is designed as a local development project and has not yet been deployed to a production environment.
- Rate limiting and production deployment configurations are not currently implemented.

## 🔮 Future Improvements

- Implement automated testing and CI/CD using GitHub Actions.
- Containerize the application using Docker.
- Deploy the application to a cloud platform.
- Introduce rate limiting and additional production security measures.
- Explore AI-assisted electronics troubleshooting.
- Improve database scalability and application performance.

## 👩‍💻 Author

**F K Sharon**

Electronics and Communication Engineering

GitHub: [Sharonhoney05](https://github.com/Sharonhoney05)

## 🔗 Project Repository

[View CircuitSage on GitHub](https://github.com/Sharonhoney05/CircuitSage)