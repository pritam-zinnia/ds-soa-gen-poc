# Project Structure

## 📁 Directory Layout

```
ds-soa-gen-poc/
├── 📁 app/                          # Main application package
│   ├── __init__.py                  # Package initialization
│   ├── main.py                      # FastAPI app entry point
│   ├── config.py                    # Configuration management
│   ├── database.py                  # Database operations (using Polars + pyodbc)
│   └── 📁 api/                      # API routes
│       ├── __init__.py              # API package initialization
│       └── soa_filter.py            # SOA filter endpoints
├── 📁 config/                       # Configuration files
│   ├── config.yaml                  # Main configuration (contains sensitive data)
│   └── config.yaml.example          # Configuration template
├── 📁 scripts/                      # Utility scripts
│   └── test_db.py                   # Database connection test
├── run.py                           # Simple startup script
├── requirements.txt                  # Python dependencies
├── README.md                        # Project documentation
├── PROJECT_STRUCTURE.md             # This file
└── .gitignore                       # Git ignore rules
```

## 🔧 Key Files Explained

### Application Files
- **`app/main.py`**: FastAPI application with health check and API router inclusion
- **`app/config.py`**: Configuration management using Pydantic and YAML
- **`app/database.py`**: Database connection using pyodbc + Polars for high performance
- **`app/api/soa_filter.py`**: API endpoints for SOA data filtering

### Configuration Files
- **`config/config.yaml`**: Contains actual database credentials and settings
- **`config/config.yaml.example`**: Template for users to create their own config

### Utility Files
- **`scripts/test_db.py`**: Test database connectivity before starting the app
- **`run.py`**: Simple script to start the FastAPI application
- **`requirements.txt`**: All Python package dependencies

## 🚀 How to Use

### 1. Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Copy and configure your database settings
cp config/config.yaml.example config/config.yaml
# Edit config/config.yaml with your Oracle database details
```

### 2. Test Database Connection
```bash
python scripts/test_db.py
```

### 3. Run the Application
```bash
# Option 1: Using the startup script
python run.py

# Option 2: Using uvicorn directly
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
```

## 🔄 API Endpoints

- **`GET /health`** - Health check
- **`GET /api/soa/filter`** - Filter SOA data with pagination
- **`GET /api/soa/filter/{agreement_id}`** - Get specific SOA record

## 💡 Benefits of This Organization

1. **Clear Separation**: Configuration, application logic, and utilities are separated
2. **Easy Testing**: Database connection can be tested independently
3. **Simple Startup**: Multiple ways to start the application
4. **Clean Imports**: Logical import structure that's easy to understand
5. **Configuration Management**: YAML-based config with environment variable overrides
6. **Performance**: Uses Polars for fast data operations
7. **Reliability**: pyodbc provides stable Oracle database connectivity

## 🛠️ Development Workflow

1. **Make changes** to the code
2. **Test database connection** with `python scripts/test_db.py`
3. **Run the application** with `python run.py`
4. **Test API endpoints** in your browser or with tools like Postman
5. **Commit changes** to version control

## 🔍 Troubleshooting

- **Import errors**: Make sure you're running from the project root
- **Database errors**: Use `python scripts/test_db.py` to isolate connection issues
- **Configuration issues**: Check `config/config.yaml` and environment variables 