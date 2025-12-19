# Flask Enterprise Project Structure

A scalable, enterprise-level Flask application structure with proper separation of concerns, following SOLID principles and best practices.

## Project Structure

```
flask_base_project/
├── app/                          # Main application package
│   ├── __init__.py               # Application factory
│   ├── apis/                     # API endpoints
│   │   ├── __init__.py
│   │   ├── auth_api.py           # Authentication API
│   │   ├── user_api.py           # User API
│   │   └── product_api.py        # Product API
│   ├── models/                   # Database models
│   │   ├── __init__.py
│   │   ├── user_model.py         # User model
│   │   └── product_model.py      # Product model
│   ├── services/                 # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py       # Authentication service
│   │   ├── user_service.py       # User service
│   │   └── product_service.py    # Product service
│   ├── common/                   # Common utilities
│   │   ├── __init__.py
│   │   ├── helpers.py            # Helper functions
│   │   ├── decorators.py         # Custom decorators
│   │   ├── validators.py         # Input validators
│   │   ├── exceptions.py         # Custom exceptions
│   │   ├── errors.py             # Error handlers
│   │   └── commands.py           # CLI commands
│   ├── templates/                # Jinja2 templates
│   │   ├── base.html
│   │   ├── home/
│   │   │   ├── index.html
│   │   │   └── about.html
│   │   └── dashboard/
│   │       └── index.html
│   └── static/                   # Static files
│       ├── css/
│       │   └── main.css
│       └── js/
│           └── main.js
├── config/                      # Configuration
│   └── __init__.py              # Config classes
├── database/                    # Database utilities
│   └── migrations/              # Flask-Migrate migrations
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables example
├── .gitignore                   # Git ignore file
└── README.md                    # This file
```

## Features

- **Application Factory Pattern**: Modular app creation
- **Blueprint Architecture**: Organized API endpoints
- **Service Layer**: Business logic separation
- **Model Layer**: Database models with proper relationships
- **Common Utilities**: Reusable helpers, decorators, validators
- **Error Handling**: Centralized error handling
- **Database Migrations**: Flask-Migrate integration
- **Configuration Management**: Environment-based config
- **Security**: Password hashing, input validation
- **CLI Commands**: Custom Flask commands

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd flask_base_project
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Run the application**
   ```bash
   python run.py
   # Or
   flask run
   ```

## Usage

### Running the Application

```bash
# Development
python run.py

# Production (with Gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Creating a User

```bash
flask create-user --email admin@example.com --password Admin123! --name Admin --admin
```

### Database Migrations

```bash
# Create migration
flask db migrate -m "Description"

# Apply migration
flask db upgrade

# Rollback migration
flask db downgrade
```

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `POST /api/auth/logout` - User logout

### Users
- `GET /api/users` - Get all users (paginated)
- `GET /api/users/<id>` - Get user by ID
- `PUT /api/users/<id>` - Update user
- `DELETE /api/users/<id>` - Delete user

### Products
- `GET /api/products` - Get all products (paginated)
- `GET /api/products/<id>` - Get product by ID
- `POST /api/products` - Create product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

## Development Guidelines

### Adding a New Model

1. Create model file in `app/models/`
2. Import in `app/models/__init__.py`
3. Create migration: `flask db migrate -m "Add ModelName"`
4. Apply migration: `flask db upgrade`

### Adding a New API

1. Create API file in `app/apis/`
2. Import in `app/apis/__init__.py`
3. Create corresponding service in `app/services/`

### Adding a New Service

1. Create service file in `app/services/`
2. Implement business logic
3. Use models and common utilities

## Configuration

Configuration is managed through environment variables and config classes in `config/__init__.py`. Set the following in your `.env` file:

- `FLASK_ENV`: Environment (development, production, testing)
- `SECRET_KEY`: Secret key for sessions
- `DATABASE_URL`: Database connection string
- `CORS_ENABLED`: Enable CORS
- `CORS_ORIGINS`: Allowed CORS origins

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app
```

## Security Considerations

- Passwords are hashed using Werkzeug's password hashing
- Input validation on all API endpoints
- SQL injection protection via SQLAlchemy ORM
- CORS configuration for API security
- Environment-based secret keys

## Production Deployment

1. Set `FLASK_ENV=production` in `.env`
2. Use PostgreSQL database
3. Set strong `SECRET_KEY`
4. Use Gunicorn or similar WSGI server
5. Enable HTTPS
6. Configure proper CORS origins
7. Set up logging
8. Use environment variables for sensitive data

## License

This project structure is provided as a template for enterprise-level Flask applications.

