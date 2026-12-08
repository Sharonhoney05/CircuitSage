# CircuitSage ⚡

**AI-powered Electronics Circuit Troubleshooting Assistant**

CircuitSage is a backend application built using Python and FastAPI that helps users troubleshoot common electronics circuit problems and manage their electronics-related questions.

## 🚀 Features

- **User Registration:** Create an account with secure password hashing.
- **User Authentication:** JWT-based authentication.
- **Ask Questions:** Submit and save electronics-related questions.
- **Question Management:** Retrieve, update and delete saved questions.
- **Circuit Troubleshooting:** Identify possible causes and solutions for common circuit problems.
- **Database Integration:** Store user and question data using SQLite and SQLAlchemy.
- **Input Validation:** Validate incoming API requests using Pydantic.
- **Error Handling:** Handle database errors and invalid requests.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| JWT | Authentication |
| Argon2 | Password hashing |
| Pytest | Automated testing |

## 📂 Project Structure

```text
CircuitSage/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── security.py
│   └── troubleshooting.py
│
├── static/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── tests/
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

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure the required application secrets. Never commit real secrets to GitHub.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## 📖 API Documentation

Once the application is running, access the interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Application health check |
| POST | `/register` | Register a user |
| POST | `/login` | Authenticate a user |
| POST | `/ask` | Submit an electronics question |
| GET | `/questions` | Retrieve saved questions |
| PUT | `/questions/{question_id}` | Update a question |
| DELETE | `/questions/{question_id}` | Delete a question |
| POST | `/troubleshoot` | Troubleshoot circuit problems |

## 🧪 Testing

Run the automated test suite using:

```bash
py -m pytest -v
```

The project has successfully passed **30 automated tests** covering API functionality, authentication, database operations, security and error handling.

## 🔐 Security

- Passwords are securely hashed using Argon2.
- Protected endpoints use JWT authentication.
- User-specific question access is enforced.
- Sensitive configuration values are kept in environment variables.

## 🎯 Project Objective

The objective of CircuitSage is to combine electronics knowledge with backend software development by building a structured REST API application with authentication, database integration, validation and testing.

## 👩‍💻 Author

**F K Sharon**

Electronics and Communication Engineering  
2027 Batch
