# CircuitSage âš¡

**Full-Stack Electronics Circuit Troubleshooting Assistant**

CircuitSage is a full-stack web application designed to help users understand and troubleshoot common electronics circuit problems. Built with Python, FastAPI, SQLite, and JavaScript, it provides secure user authentication, personalized question management, and rule-based electronics troubleshooting.

The application is containerized using Docker and includes automated testing and continuous integration through GitHub Actions.

## ðŸš€ Features

### User Authentication
- User registration and login.
- Password hashing using Argon2.
- JWT-based authentication.
- Protected API endpoints.
- User-specific question access.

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
- Safety warnings where applicable.

### Frontend
- Responsive web interface.
- Registration and login forms.
- Dashboard with welcome and session information.
- Question submission and history management.
- Troubleshooting report display.

### Docker Containerization
- Docker-based application deployment.
- Docker Compose configuration.
- Persistent SQLite database storage using Docker volumes.
- Configurable database location.
- Environment-based secret configuration.

### Testing and Continuous Integration
- Automated tests using pytest.
- GitHub Actions CI workflow.
- Automated test execution on pushes and pull requests.

## ðŸ› ï¸ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| FastAPI | REST API framework |
| SQLite | Database |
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
| Docker Compose | Container orchestration |

## ðŸ“¸ Application Screenshots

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

## ðŸ“‚ Project Structure

```text
CircuitSage/
â”‚
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ main.py
â”‚   â”œâ”€â”€ database.py
â”‚   â”œâ”€â”€ models.py
â”‚   â”œâ”€â”€ security.py
â”‚   â”œâ”€â”€ troubleshooting.py
â”‚   â”‚
â”‚   â””â”€â”€ static/
â”‚       â”œâ”€â”€ index.html
â”‚       â”œâ”€â”€ style.css
â”‚       â””â”€â”€ script.js
â”‚
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ test_api.py
â”‚   â”œâ”€â”€ test_auth.py
â”‚   â”œâ”€â”€ test_database.py
â”‚   â”œâ”€â”€ test_error_handling.py
â”‚   â””â”€â”€ test_security.py
â”‚
â”œâ”€â”€ screenshots/
â”‚   â”œâ”€â”€ 01-authentication.png
â”‚   â”œâ”€â”€ 02-dashboard-welcome.png
â”‚   â”œâ”€â”€ 03-core-features.png
â”‚   â”œâ”€â”€ 04-troubleshooting-report.png
â”‚   â”œâ”€â”€ 05-question-history.png
â”‚   â””â”€â”€ 06-api-documentation.png
â”‚
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”‚       â””â”€â”€ ci.yml
â”‚
â”œâ”€â”€ .dockerignore
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â”œâ”€â”€ Dockerfile
â”œâ”€â”€ compose.yaml
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ README.md
â””â”€â”€ circuitsage.db
```

*The local SQLite database and environment files are excluded from Git.*

## âš™ï¸ Installation and Setup

### Prerequisites

- Python 3.12 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Sharonhoney05/CircuitSage.git
```

```bash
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

Create a `.env` file in the project root using `.env.example` as a reference.

Configure a secure `SECRET_KEY` in your `.env` file.

Do not commit your actual `.env` file or expose its secret value.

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

## ðŸ³ Docker Deployment

CircuitSage supports containerized deployment using Docker and Docker Compose.

### Prerequisites

- Docker Desktop
- Docker Engine
- Docker Compose

### 1. Configure environment variables

Ensure your project root contains a configured `.env` file with a valid `SECRET_KEY`.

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

Open:

http://localhost:8000/

API documentation:

http://localhost:8000/docs

Health check:

http://localhost:8000/health

### 7. Stop the application

```bash
docker compose down
```

**Persistent Database Storage**

Docker Compose uses a named volume:

`circuitsage_circuitsage_data`

The SQLite database is stored inside the container at:

`/app/data/circuitsage.db`

The named volume preserves application data across container restarts and rebuilds.

To stop the application without deleting the database, use:

```bash
docker compose down
```

**Important:** Avoid `docker compose down -v` unless you intentionally want to delete the persistent database volume.

The local development database and Docker database are separate by default.

## ðŸ”Œ API Endpoints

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

## ðŸ” Supported Troubleshooting Categories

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

## ðŸ§ª Testing

CircuitSage uses pytest for automated testing.

Run the test suite:

```bash
python -m pytest -q
```

### Test Results

| Metric | Result |
|---|---:|
| Total tests | 30 |
| Passed | 30 |
| Failed | 0 |

The tests cover API functionality, authentication, database operations, error handling, and security.

## ðŸ”„ Continuous Integration

GitHub Actions is configured to automatically execute the test suite.

The CI workflow:

- Runs on pushes to the `main` branch.
- Runs on pull requests targeting `main`.
- Supports manual execution.
- Uses Python 3.12.
- Installs dependencies from `requirements.txt`.
- Executes the pytest test suite.

This helps verify application functionality whenever changes are pushed to the repository.

## ðŸ” Security

CircuitSage incorporates several security measures:

- Argon2 password hashing.
- JWT-based authentication.
- Protected API endpoints.
- User-specific question access.
- Input validation.
- Environment-based secret configuration.
- Missing or empty secret-key validation.
- Exclusion of `.env` and local database files from Git.
- Docker build-context exclusions for sensitive files.

## ðŸ“Œ Project Information

| Attribute | Details |
|---|---|
| Project Name | CircuitSage |
| Version | 1.0.0 |
| Project Type | Full-Stack Web Application |
| Backend | Python and FastAPI |
| Database | SQLite |
| Frontend | HTML, CSS and JavaScript |
| Testing | pytest |
| Deployment | Docker and Docker Compose |
| CI/CD | GitHub Actions |
| Test Coverage | 30 passing tests |

## ðŸš§ Future Enhancements

- AI-powered electronics troubleshooting.
- Integration with electronics component databases.
- More troubleshooting categories.
- Enhanced diagnostic recommendations.
- Advanced circuit analysis capabilities.

## ðŸ‘©â€ðŸ’» Author

**F K Sharon**

Electronics and Communication Engineering
BITM Ballari | 2027 Batch

GitHub: [Sharonhoney05](https://github.com/Sharonhoney05)

Project Repository: [CircuitSage](https://github.com/Sharonhoney05/CircuitSage)

---

**CircuitSage â€” Making Electronics Troubleshooting Simpler.** âš¡
