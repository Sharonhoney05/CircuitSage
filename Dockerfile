FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent Python from creating bytecode files
ENV PYTHONDONTWRITEBYTECODE=1

# Show logs immediately
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app ./app

# Create persistent database directory
RUN mkdir -p /app/data

# Configure SQLite database location
ENV DATABASE_URL=sqlite:////app/data/circuitsage.db

# Expose FastAPI port
EXPOSE 8000

# Start application
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]