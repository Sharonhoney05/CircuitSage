# CircuitSage ⚡

![CI](https://github.com/Sharonhoney05/CircuitSage/actions/workflows/ci.yml/badge.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Full-Stack Electronics Circuit Troubleshooting Assistant**

[**Live Demo – CircuitSage**](https://circuitsage.onrender.com) | [GitHub Repository](https://github.com/Sharonhoney05/CircuitSage)

CircuitSage is a full-stack web application designed to help users understand and troubleshoot common electronics circuit problems.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

CircuitSage is a full-stack web application designed to help users understand and troubleshoot common electronics circuit problems. Built using Python, FastAPI, SQLAlchemy, and JavaScript, it provides secure user authentication, personalized question management, and rule-based electronics troubleshooting.

The application includes Docker containerization, automated testing with pytest, continuous integration through GitHub Actions, and cloud deployment using Render and Neon PostgreSQL.

## 🚀 Features

### User Authentication
- User registration and login.
- Password hashing using Argon2.
- JWT-based authentication using HS256.
- Protected API endpoints.
### Question Management
- Submit electronics-related questions.
- View saved question history.
- Search and manage previous questions.
- Edit and delete saved questions.
- User-level data isolation.

### Circuit Troubleshooting
- Rule-based troubleshooting system.
- Eight supported troubleshooting categories.
- Identification of possible causes.
- Suggested troubleshooting guidance.
- Electrical safety warnings where applicable.

### Frontend
- Responsive web interface.
- Registration and login forms.
- Dashboard with welcome and session information.
- Question submission and history management.
- Troubleshooting report display.

### Docker Containerization
- Docker-based application deployment.
- Docker Compose configuration.
- Persistent SQLite database storage using a named volume for local Docker usage.
- Configurable database location.
- Environment-based secret configuration.

### Testing and Continuous Integration
- Automated test suite using pytest.
- GitHub Actions CI workflow.
- Automated test execution on pushes and pull requests.
- 30 automated tests passing.

### Cloud Deployment
- Application deployed using Render.
- Neon PostgreSQL used as the production database.
- Environment-based database and secret configuration.
- Publicly accessible application dashboard.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL (Neon) | Production database |
| SQLite | Local development database |
| SQLAlchemy | ORM and database operations |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality |
| Argon2 | Password hashing |
| JWT | Authentication |
| Pydantic | Data validation |
| pytest | Automated testing |
| Git & GitHub | Version control |
| GitHub Actions | Continuous integration |
| Docker | Application containerization |
| Docker Compose | Local container orchestration |
| Render | Cloud application hosting |

## 🏗️ System Architecture

CircuitSage follows a layered architecture in which the frontend communicates with the FastAPI backend, which uses SQLAlchemy for database operations.

### Application Architecture

```text
       User
        |
        v
     Browser
  (HTML, CSS, JS)
        |
        v
     FastAPI
  (REST API Layer)
        |
        v
   SQLAlchemy
    (ORM Layer)
        |
        v
     Database
 (SQLite / PostgreSQL)
```

### Cloud Deployment Architecture

```text
       User
        |
        v
   Web Browser
        |
        v
      Render
 (FastAPI Application)
        |
        v
   SQLAlchemy
        |
        v
 Neon PostgreSQL
 (Production Database)
```

The backend handles authentication, request validation, question management, and troubleshooting operations.

## 🌐 Live Deployment

CircuitSage is deployed and publicly accessible.

| Component | Service |
|---|---|
| Application hosting | Render |
| Production database | Neon PostgreSQL |
| Containerization | Docker |
| Source code | GitHub |

**Live Application:** https://circuitsage.onrender.com

The deployed application supports user registration, login, question submission, saved question management, and circuit troubleshooting.

**Note:** The Render free instance may spin down after inactivity. The first request after an idle period may take approximately 50 seconds or longer to respond.

## 📸 Application Screenshots

### 1. Authentication
![Authentication](screenshots/01-authentication.png)

### 2. Dashboard
![Dashboard](screenshots/02-dashboard-welcome.png)

### 3. Core Features
![Core Features](screenshots/03-core-features.png)

### 4. Troubleshooting Report
![Troubleshooting Report](screenshots/04-troubleshooting-report.png)

### 5. Question History
![Question History](screenshots/05-question-history.png)

### 6. API Documentation
![API Documentation](screenshots/06-api-documentation.png)

## 📂 Project Structure

```text
CircuitSage/
|
|-- app/
|   |-- __init__.py
|   |-- main.py
|   |-- database.py
|   |-- models.py
|   |-- security.py
|   |-- troubleshooting.py
|   |
|   |-- static/
|       |-- index.html
|       |-- style.css
|       |-- script.js
|
|-- tests/
|   |-- test_api.py
|   |-- test_auth.py
|   |-- test_database.py
|   |-- test_error_handling.py
|   |-- test_security.py
|
|-- screenshots/
|   |-- 01-authentication.png
|   |-- 02-dashboard-welcome.png
|   |-- 03-core-features.png
|   |-- 04-troubleshooting-report.png
|   |-- 05-question-history.png
|   |-- 06-api-documentation.png
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- .dockerignore
|-- .env.example
|-- .gitignore
|-- Dockerfile
|-- compose.yaml
|-- requirements.txt
|-- README.md
```

*Local databases, virtual environments, and environment files containing secrets are excluded from Git.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Sharonhoney05/CircuitSage.git
cd CircuitSage
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
py -3.12 -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3.12 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```


### 4. Configure environment variables

Create your local environment file from the example.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Generate a secure secret key.

**Windows (PowerShell):**

```powershell
py -c "import secrets; print(secrets.token_urlsafe(32))"
```

**macOS / Linux:**

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copy the generated value into `.env`:

```env
SECRET_KEY=your_generated_secret_key
```

Replace the placeholder with your generated key.

**Security note:** Never commit your actual `.env` file or expose your secret key. The `.env` file is excluded through `.gitignore`.


#### Environment variables

| Variable | Description | Configuration |
|---|---|---|
| `SECRET_KEY` | Secret key used to sign and validate JWT access tokens. | Required |
| `DATABASE_URL` | Database connection URL. Defaults to local SQLite (`sqlite:///./circuitsage.db`) when not configured. | Optional locally; required for production PostgreSQL |

**Production configuration:** CircuitSage uses Neon PostgreSQL in production through `DATABASE_URL`. Keep database credentials and secret keys private. Configure them through your hosting provider's environment settings rather than committing them to Git.



### 5. Run the application

```bash
uvicorn app.main:app --reload
```

### 6. Access the application

| Resource | URL |
|---|---|
| Dashboard | http://127.0.0.1:8000/ |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

## 🐳 Docker Deployment

CircuitSage supports containerized deployment using Docker and Docker Compose.

### Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose

### 1. Configure environment variables

Ensure that a configured `.env` file exists in the project root with a valid `SECRET_KEY`.

### 2. Build the Docker image

```bash
docker compose build
```

### 3. Start the application

```bash
docker compose up -d
```

### 4. Check the running container

```bash
docker compose ps
```

### 5. View application logs

```bash
docker compose logs -f
```

### 6. Access CircuitSage

- Dashboard: http://localhost:8000/
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### 7. Stop the application

```bash
docker compose down
```

### Persistent Database Storage

Docker Compose uses a named volume configured in `compose.yaml` to persist the SQLite database.

The database is stored inside the container at:

```text
/app/data/circuitsage.db
```

The named volume preserves application data across container restarts and rebuilds.

To stop the application without deleting the persistent database, use:

```bash
docker compose down
```

**Important:** Avoid `docker compose down -v` unless you intentionally want to delete the persistent database volume.

The local development database, Docker database, and production PostgreSQL database are separate environments.

## 🔌 API Endpoints

CircuitSage provides nine API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serve the application dashboard |
| GET | `/health` | Application health check |
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| POST | `/ask` | Submit an electronics question |
| GET | `/questions` | Retrieve saved questions |
| PUT | `/questions/{question_id}` | Update a saved question |
| DELETE | `/questions/{question_id}` | Delete a saved question |
| POST | `/troubleshoot` | Troubleshoot a circuit problem |

Protected endpoints require valid authentication credentials.

Interactive API documentation is available through Swagger UI at `/docs`.

## 🔍 Supported Troubleshooting Categories

CircuitSage currently supports eight categories:

1. LED not glowing
2. LED glowing dimly
3. Circuit overheating
4. LED flickering
5. Circuit not powering on
6. Short circuit
7. Resistor overheating
8. Motor not rotating

The troubleshooting engine identifies possible causes and provides guidance, including relevant electrical safety warnings.

## 🛡️ Security Implementation

CircuitSage incorporates the following security mechanisms:

| Security Feature | Implementation |
|---|---|
| Password storage | Argon2 password hashing |
| Authentication | JSON Web Tokens (JWT) |
| JWT algorithm | HS256 |
| Access token expiry | 30 minutes |
| Secret management | Environment variables |
| Protected endpoints | Bearer token authentication |
| Data isolation | User-specific question access |
| Request validation | Pydantic validation |

Passwords are stored as secure hashes rather than plaintext.

Authentication tokens are validated before protected operations are performed.

## 📏 Input Validation

The application applies input validation to important user-provided fields.

| Field | Validation |
|---|---|
| Username | 3–50 characters |
| Password | 8–128 characters |
| Question | 3–300 characters |
| Troubleshooting description | 3–100 characters |
| Question history limit | Default 10, maximum 100 |

These limits help maintain consistent and predictable API input handling.

## 🧪 Automated Testing

CircuitSage uses pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -q
```

### Test Results

| Metric | Result |
|---|---:|
| Automated tests | 30 |
| Passed | 30 |
| Failed | 0 |

The test suite covers:

- API functionality
- Authentication
- Database operations
- Error handling
- Security mechanisms

## 🔄 Continuous Integration

GitHub Actions is configured to automatically execute the test suite.

The CI workflow:

- Runs on pushes to the `main` branch.
- Runs on pull requests targeting `main`.
- Supports manual execution.
- Uses Python 3.12.
- Installs dependencies from `requirements.txt`.
- Executes the pytest test suite.

This helps verify application functionality whenever changes are pushed to the repository.

## ⚠️ Current Limitations

- **Rule-based troubleshooting:** The troubleshooting engine uses predefined rules and is not an AI-powered diagnostic system.
- **Access-token authentication:** JWT access tokens expire after 30 minutes; refresh-token functionality is not currently implemented.
- **Free hosting:** The Render free instance may spin down after inactivity, causing delayed initial responses.
- **Rate limiting:** The troubleshooting endpoint does not currently implement rate limiting.
- **Diagnostic accuracy:** Troubleshooting suggestions are guidance for common problems and do not replace professional electrical inspection.

## 🚀 Future Enhancements

- Integration of AI-assisted electronics troubleshooting.
- Rate limiting and additional API protection.
- Refresh-token authentication.
- Expanded troubleshooting categories and diagnostic capabilities.
- Enhanced monitoring and application performance.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 👩‍💻 Author

**F K Sharon**

Electronics and Communication Engineering

BITM Ballari | 2027 Batch

GitHub: [Sharonhoney05](https://github.com/Sharonhoney05)

Project Repository: [CircuitSage](https://github.com/Sharonhoney05/CircuitSage)

---

**CircuitSage — Making Electronics Troubleshooting Simpler.** ⚡