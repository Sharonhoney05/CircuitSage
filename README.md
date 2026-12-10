# CircuitSage ⚡

**Full-Stack Electronics Circuit Troubleshooting Assistant**

CircuitSage is a full-stack web application built using Python, FastAPI, SQLite, and JavaScript. It allows users to register, authenticate, submit electronics-related questions, manage saved questions, and troubleshoot common circuit problems through a rule-based knowledge base.

## 📸 Application Screenshots

### 1. User Authentication

Registration and login interface.

![CircuitSage Authentication](screenshots/01-authentication.png)

### 2. Dashboard Welcome

Personalized welcome screen after successful login.

![CircuitSage Dashboard Welcome](screenshots/02-dashboard-welcome.png)

### 3. Core Features

Electronics question submission and circuit troubleshooting interface.

![CircuitSage Core Features](screenshots/03-core-features.png)

### 4. Circuit Troubleshooting

Diagnostic report displaying possible causes, suggested solutions, and electrical safety warnings.

![CircuitSage Troubleshooting](screenshots/04-troubleshooting-report.png)

### 5. Question History

Saved electronics questions with edit and delete functionality.

![CircuitSage Question History](screenshots/05-question-history.png)

### 6. API Documentation

Interactive REST API documentation powered by FastAPI Swagger UI.

![CircuitSage API Documentation](screenshots/06-api-documentation.png)

## 📊 Project Overview

| Metric | Value |
|---|---:|
| Python version used | 3.12.3 |
| Direct dependencies | 9 |
| REST API endpoints | 9 |
| JWT access-token validity | 30 minutes |

## 🚀 Features

### 1. User Authentication

- User registration with username and email validation.
- Password hashing using Argon2id.
- Login using username or email.
- JWT-based authentication using HS256.
- Access tokens expire after 30 minutes.
- Protected endpoints require a valid Bearer token.

### 2. Electronics Question Management

- Submit and save electronics-related questions.
- Retrieve user-specific question history.
- Search questions using keywords.
- Update existing questions.
- Delete saved questions.
- Pagination using `limit` and `skip` parameters.
- Users can only access their own saved questions.

### 3. Circuit Troubleshooting

Provides rule-based troubleshooting guidance for 8 supported problem categories:

1. LED not glowing
2. LED glowing dimly
3. Circuit overheating
4. LED flickering
5. Circuit not powering on
6. Short circuit
7. Resistor overheating
8. Motor not rotating

Each troubleshooting response includes:

- Possible causes.
- Suggested solutions.
- Electrical safety warnings.

### 4. Frontend Dashboard

- User registration and login interface.
- Electronics question submission.
- Circuit troubleshooting interface.
- Question history display.
- Search, update, and delete operations.
- Responsive layout using HTML and CSS.
- JavaScript integration with FastAPI endpoints.

### 5. Backend and Database

- REST API development using FastAPI.
- SQLite database integration.
- SQLAlchemy ORM.
- Pydantic request validation and response models.
- Database transaction handling and rollback.
- Application logging and error handling.

## 🏗️ Architecture

CircuitSage follows a simple client-server architecture:

```text
Browser (HTML, CSS, JavaScript)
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

The frontend communicates with FastAPI endpoints, while SQLAlchemy manages database operations with SQLite.

## 🔐 Security

CircuitSage implements the following security measures:

- **Password security:** Passwords are hashed using Argon2id through `pwdlib`.
- **Authentication:** JWT access tokens use the HS256 algorithm.
- **Token expiration:** Access tokens expire after 30 minutes.
- **User isolation:** Question retrieval, updates, and deletions are restricted to the authenticated user's records.
- **Secret management:** The JWT secret is loaded from the local `.env` file. Application startup fails if the secret is missing or empty.
- **Input validation:** Request fields have defined minimum and maximum lengths.
- **Protected endpoints:** Electronics question management requires valid authentication.

## 🛠️ Technology Stack

| Technology | Version / Purpose |
|---|---|
| Python | 3.12.3 |
| FastAPI | 0.165.0 |
| Uvicorn | 0.55.0 |
| SQLAlchemy | 2.1.9 |
| SQLite | Relational database |
| Pydantic | Request validation and data models |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality and API integration |
| PyJWT | 2.15.1 |
| pwdlib[argon2] | 0.4.2 |
| email-validator | 2.4.0 |
| python-dotenv | 1.2.4 |
| Pytest | 9.2.0 |
| HTTPX | 0.29.0 |

## 📂 Project Structure

```text
CircuitSage/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── security.py
│   ├── troubleshooting.py
│   │
│   └── static/
│       ├── index.html
│       ├── script.js
│       └── style.css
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

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sharonhoney05/CircuitSage.git
cd CircuitSage
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Generate a secure secret key:

```powershell
py -c "import secrets; print(secrets.token_urlsafe(32))"
```

Open `.env` and replace the blank value with your generated secret:

```env
SECRET_KEY=your_generated_secret_key
```

**Important:** Never commit your `.env` file or expose your secret key publicly. The `.env.example` file is a template and does not contain an actual secret.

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

CircuitSage provides 9 API endpoints.

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/` | Serve frontend dashboard | Public |
| GET | `/health` | Application health check | Public |
| POST | `/register` | Register a new user | Public |
| POST | `/login` | Authenticate a user | Public |
| POST | `/ask` | Submit an electronics question | Required |
| GET | `/questions` | Retrieve question history | Required |
| PUT | `/questions/{question_id}` | Update a saved question | Required |
| DELETE | `/questions/{question_id}` | Delete a saved question | Required |
| POST | `/troubleshoot` | Troubleshoot a circuit problem | Public |

### Input Validation Limits

| Input | Minimum | Maximum |
|---|---:|---:|
| Username | 3 characters | 50 characters |
| Password | 8 characters | 128 characters |
| Electronics question | 3 characters | 300 characters |
| Troubleshooting problem | 3 characters | 100 characters |
| Login username/email field | 3 characters | 255 characters |

### Question History Pagination

- Default `limit`: 10
- Maximum `limit`: 100
- Minimum `limit`: 1
- Default `skip`: 0

## 🧪 Testing

CircuitSage includes an automated test suite using Pytest and HTTPX.

Run the tests using:

```bash
py -m pytest -q
```

**Latest verified test results:**

- Total tests: 30
- Passed: 30
- Failed: 0

## ⚠️ Limitations

- Troubleshooting is rule-based and does not currently use a machine learning or large language model.
- JWT authentication does not currently support refresh tokens.
- SQLite is intended for local development and single-instance use rather than large-scale concurrent deployments.
- The `/troubleshoot` endpoint is public and does not currently implement rate limiting.

## 🔮 Future Improvements

- Implement CI/CD automation.
- Add Docker support.
- Deploy the application to a cloud platform.
- Introduce API rate limiting.
- Explore LLM-assisted electronics troubleshooting.
- Improve scalability and production deployment support.

## 👩‍💻 Author

**F K Sharon**

Electronics and Communication Engineering  
2027 Batch

## 🔗 Repository

[GitHub – CircuitSage](https://github.com/Sharonhoney05/CircuitSage)