# FastAPI Boilerplate with JWT Auth and PostgreSQL

A production-ready FastAPI boilerplate template with JWT authentication, PostgreSQL database, Docker support, and modern project structure. Perfect for quickly starting new FastAPI projects with authentication and database integration.

## 🚀 Features

- **FastAPI** - Modern, fast web framework for building APIs
- **JWT Authentication** - Secure token-based authentication with access and refresh tokens
- **PostgreSQL Database** - Production-ready database with SQLAlchemy ORM
- **Docker Support** - Complete Docker setup with docker-compose
- **Alembic Migrations** - Database migration management
- **Pydantic Models** - Type-safe request/response validation
- **CORS Support** - Cross-origin resource sharing enabled
- **Environment Configuration** - Easy configuration management
- **Structured Project Layout** - Clean, scalable project organization

## 📋 Prerequisites

Before using this template, make sure you have:

- Python 3.11+
- Docker and Docker Compose
- Git

## 🛠️ Installation

### Option 1: Using Cookiecutter (Recommended)

1. **Install cookiecutter** (if not already installed):
   ```bash
   pip install cookiecutter
   ```

2. **Generate your project**:
   ```bash
   cookiecutter https://github.com/arpit-p/fastapi-boilerplate-cookiecutter.git
   ```

3. **Follow the prompts** to customize your project:
   - `project_name`: Your project name (e.g., "My Awesome API")
   - `description`: Brief description of your project
   - `author_name`: Your name
   - `python_version`: Python version (default: 3.11)



## 🚀 Quick Start

### Using Docker (Recommended)

1. **Start the services**:
   ```bash
   docker-compose up --build
   ```

2. **Access your API**:
   - API Documentation: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc
   - API Base URL: http://localhost:8000

### Using Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start PostgreSQL** (using Docker):
   ```bash
   docker-compose up db -d
   ```

4. **Run database migrations**:

   ```bash
   alembic upgrade head
   ```

5. **Start the development server**:
   ```bash
   uvicorn app.main:app --reload
   ```

## 📁 Project Structure

```
your-project/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── routes/
│   │           ├── auth.py          # Authentication endpoints
│   │           └── users.py         # User management endpoints
│   ├── core/
│   │   ├── config.py               # Application configuration
│   │   └── security.py             # JWT and password utilities
│   ├── db/
│   │   ├── models/
│   │   │   └── user.py             # User database model
│   │   └── session.py              # Database session management
│   ├── schemas/
│   │   └── user.py                 # Pydantic schemas
│   ├── services/
│   │   └── auth_service.py         # Authentication business logic
│   ├── dependencies.py             # FastAPI dependencies
│   └── main.py                     # Application entry point
├── docker-compose.yml              # Docker services configuration
├── dockerfile                      # Docker image definition
├── requirements.txt                # Python dependencies
└── .env.example                    # Environment variables template
```

## 🔐 Authentication

The boilerplate includes a complete JWT authentication system:

### Available Endpoints

- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get tokens
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/me` - Get current user info
- `POST /api/v1/auth/logout` - Logout (client-side token removal)

### Example Usage

**Register a new user**:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword"
  }'
```

**Login**:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=securepassword"
```

**Access protected endpoint**:
```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🗄️ Database

### Models

- **User**: Basic user model with email, password, and timestamps

### Migrations

The project uses Alembic for database migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

## ⚙️ Configuration

Key configuration options in `app/core/config.py`:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT signing secret (change in production!)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Access token lifetime
- `REFRESH_TOKEN_EXPIRE_DAYS`: Refresh token lifetime
- `ALGORITHM`: JWT signing algorithm

## 🐳 Docker

### Services

- **web**: FastAPI application (port 8000)
- **db**: PostgreSQL database (port 5432)

### Commands

```bash
# Start all services
docker-compose up

# Start in background
docker-compose up -d

# Rebuild and start
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f web
```

## 🧪 Development

### Adding New Endpoints

1. Create route file in `app/api/v1/routes/`
2. Add router to `app/main.py`
3. Create schemas in `app/schemas/`
4. Add business logic in `app/services/`

### Adding New Models

1. Create model in `app/db/models/`
2. Generate migration: `alembic revision --autogenerate -m "Add new model"`
3. Apply migration: `alembic upgrade head`

### Environment Variables

Create a `.env` file with:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
SECRET_KEY=your-super-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=4
```

## 📚 API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/arpit-p/fastapi-boilerplate-cookiecutter/issues) page
2. Create a new issue with detailed information
3. Join our community discussions

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - The web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - The ORM
- [Cookiecutter](https://cookiecutter.readthedocs.io/) - The template engine

---

**Happy coding! 🚀**
