# Flask Project Commands Reference

Complete reference guide for all commands used in this Flask project.

## Table of Contents

- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Database Commands](#database-commands)
- [Database Migrations](#database-migrations)
- [Custom CLI Commands](#custom-cli-commands)
- [Development Commands](#development-commands)
- [Testing Commands](#testing-commands)
- [Production Commands](#production-commands)
- [Environment Variables](#environment-variables)

---

## Setup & Installation

### Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Install Dependencies

```bash
# Install all dependencies from requirements.txt
pip install -r requirements.txt

# Install specific package
pip install package-name

# Install package and add to requirements.txt
pip install package-name && pip freeze > requirements.txt
```

### Update Requirements

```bash
# Generate requirements.txt from installed packages
pip freeze > requirements.txt
```

---

## Running the Application

### Development Mode

```bash
# Run using Python directly
python run.py

# Run using Flask CLI
flask run

# Run on specific host and port
flask run --host=0.0.0.0 --port=5000

# Run with debug mode enabled
FLASK_DEBUG=True python run.py

# Run with custom environment
FLASK_ENV=development python run.py
```

### Production Mode

```bash
# Using Gunicorn (recommended for production)
gunicorn -w 4 -b 0.0.0.0:5000 run:app

# Gunicorn with more workers
gunicorn -w 8 -b 0.0.0.0:5000 --timeout 120 run:app

# Gunicorn with logging
gunicorn -w 4 -b 0.0.0.0:5000 --access-logfile - --error-logfile - run:app

# Gunicorn with SSL (if configured)
gunicorn -w 4 -b 0.0.0.0:5000 --certfile cert.pem --keyfile key.pem run:app
```

### Using Environment Variables

```bash
# Set environment variables and run
export FLASK_ENV=production
export FLASK_DEBUG=False
export SECRET_KEY=your-secret-key
python run.py

# Or use .env file (recommended)
# Create .env file from .env.example
cp .env.example .env
# Edit .env with your values
python run.py
```

---

## Database Commands

### Initialize Database

```bash
# Initialize database (creates all tables)
flask init-db

# Or using Python
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

### Drop Database

```bash
# Drop all database tables (WARNING: This deletes all data!)
flask drop-db
```

### Database Shell

```bash
# Open Flask shell with database context
flask shell

# In Flask shell, you can interact with models:
# >>> from app.models import User
# >>> User.query.all()
# >>> user = User.query.first()
```

---

## Database Migrations

### Initialize Migrations (First Time Only)

```bash
# Initialize Flask-Migrate (creates migrations directory)
flask db init
```

### Create Migration

```bash
# Create a new migration after model changes
flask db migrate -m "Description of changes"

# Examples:
flask db migrate -m "Add User model"
flask db migrate -m "Add Token model for authentication"
flask db migrate -m "Add email index to users table"
flask db migrate -m "Update Product model with new fields"
```

### Apply Migrations

```bash
# Apply all pending migrations
flask db upgrade

# Apply specific migration version
flask db upgrade <revision>

# Apply next migration
flask db upgrade +1
```

### Rollback Migrations

```bash
# Rollback last migration
flask db downgrade

# Rollback to specific version
flask db downgrade <revision>

# Rollback one step
flask db downgrade -1
```

### Migration History

```bash
# Show migration history
flask db history

# Show current migration version
flask db current

# Show migration branches
flask db branches

# Show migration heads
flask db heads
```

### Merge Migrations

```bash
# Merge migration branches
flask db merge -m "Merge migration branches" <revision1> <revision2>
```

### Stamp Database

```bash
# Mark database as being at a specific revision (without running migrations)
flask db stamp <revision>

# Stamp as head
flask db stamp head
```

---

## Custom CLI Commands

### Create User

```bash
# Create a new user interactively
flask create-user

# Create user with options
flask create-user --email admin@example.com --password Admin123! --name Admin --admin

# Create regular user
flask create-user --email user@example.com --password User123! --name "John Doe"
```

**Options:**
- `--email`: User email address (required)
- `--password`: User password (required, hidden input)
- `--name`: User full name (required)
- `--admin`: Flag to create admin user (optional)

### Initialize Database

```bash
# Initialize database tables
flask init-db
```

### Drop Database

```bash
# Drop all database tables
flask drop-db
```

---

## Development Commands

### Code Formatting

```bash
# Format code using Black
black app/

# Format specific file
black app/models/user_model.py

# Check formatting without making changes
black --check app/

# Format with line length
black --line-length 100 app/
```

### Linting

```bash
# Run flake8 linter
flake8 app/

# Run with specific configuration
flake8 --max-line-length=100 --exclude=migrations app/

# Show statistics
flake8 --statistics app/
```

### Type Checking (if using mypy)

```bash
# Run type checker
mypy app/

# Run with strict mode
mypy --strict app/
```

### Code Quality

```bash
# Run all code quality checks
black --check app/ && flake8 app/
```

---

## Testing Commands

### Run Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_user_api.py

# Run specific test function
pytest tests/test_user_api.py::test_create_user

# Run with coverage
pytest --cov=app

# Run with coverage report
pytest --cov=app --cov-report=html

# Run with coverage and show missing lines
pytest --cov=app --cov-report=term-missing
```

### Test Options

```bash
# Run tests in parallel
pytest -n auto

# Run tests and stop on first failure
pytest -x

# Run tests and show print statements
pytest -s

# Run tests matching pattern
pytest -k "test_user"

# Run tests with markers
pytest -m "slow"
```

---

## Production Commands

### Build for Production

```bash
# Set production environment
export FLASK_ENV=production
export FLASK_DEBUG=False

# Run database migrations
flask db upgrade

# Start with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Using Systemd (Linux)

Create `/etc/systemd/system/flask-app.service`:

```ini
[Unit]
Description=Flask Application
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/flask_base_project
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 run:app

[Install]
WantedBy=multi-user.target
```

Then:

```bash
# Reload systemd
sudo systemctl daemon-reload

# Start service
sudo systemctl start flask-app

# Enable on boot
sudo systemctl enable flask-app

# Check status
sudo systemctl status flask-app

# View logs
sudo journalctl -u flask-app -f
```

### Using Docker (if configured)

```bash
# Build Docker image
docker build -t flask-app .

# Run container
docker run -p 5000:5000 flask-app

# Run with environment variables
docker run -p 5000:5000 --env-file .env flask-app
```

---

## Environment Variables

### Setting Environment Variables

```bash
# Linux/Mac - Export for current session
export FLASK_ENV=development
export FLASK_DEBUG=True
export SECRET_KEY=your-secret-key
export DATABASE_URL=sqlite:///app.db

# Windows - Set for current session
set FLASK_ENV=development
set FLASK_DEBUG=True
set SECRET_KEY=your-secret-key
set DATABASE_URL=sqlite:///app.db

# Using .env file (recommended)
# Create .env from .env.example
cp .env.example .env
# Edit .env file with your values
```

### Available Environment Variables

```bash
# Flask Configuration
FLASK_ENV=development          # Environment: development, production, testing
FLASK_DEBUG=True              # Enable/disable debug mode
SECRET_KEY=your-secret-key    # Secret key for sessions

# Database Configuration
DATABASE_URL=sqlite:///app.db  # Database connection string
# PostgreSQL example: postgresql://user:password@localhost/dbname

# CORS Configuration
CORS_ENABLED=False            # Enable CORS
CORS_ORIGINS=http://localhost:3000  # Allowed origins (comma-separated)

# JWT Configuration (if using JWT)
JWT_SECRET_KEY=your-jwt-secret-key

# Server Configuration
HOST=0.0.0.0                  # Server host
PORT=5000                     # Server port
```

---

## Quick Reference

### Most Common Commands

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Database
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Run
python run.py

# Create user
flask create-user --email admin@example.com --password Admin123! --name Admin --admin

# Testing
pytest
```

### Development Workflow

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Install/update dependencies
pip install -r requirements.txt

# 3. Run migrations
flask db upgrade

# 4. Run application
python run.py

# 5. In another terminal, run tests
pytest

# 6. Format code
black app/
```

### Production Deployment Workflow

```bash
# 1. Set production environment
export FLASK_ENV=production
export FLASK_DEBUG=False

# 2. Run migrations
flask db upgrade

# 3. Start with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

---

## Troubleshooting

### Common Issues

**Migration errors:**
```bash
# If migration fails, check current state
flask db current

# Rollback if needed
flask db downgrade

# Fix migration and try again
flask db migrate -m "Fixed migration"
flask db upgrade
```

**Database connection errors:**
```bash
# Check DATABASE_URL in .env file
# For PostgreSQL, ensure database exists:
createdb dbname

# Test connection
psql -h localhost -U username -d dbname
```

**Port already in use:**
```bash
# Find process using port 5000
lsof -i :5000  # Mac/Linux
netstat -ano | findstr :5000  # Windows

# Kill process or use different port
flask run --port=5001
```

**Import errors:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Check Python path
python -c "import sys; print(sys.path)"
```

---

## Notes

- Always activate virtual environment before running commands
- Use `.env` file for environment variables (never commit `.env` to git)
- Run migrations in production before starting the server
- Use Gunicorn or similar WSGI server for production
- Keep `requirements.txt` updated with all dependencies
- Test migrations in development before applying to production

