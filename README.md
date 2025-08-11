# SOA Filter API

A FastAPI-based REST API for filtering SOA (Service-Oriented Architecture) data from Oracle database.

## 🚀 Features

- **FastAPI**: Modern, fast web framework for building APIs
- **Oracle Database**: Direct connection using pyodbc
- **Polars**: High-performance data manipulation library
- **YAML Configuration**: Easy configuration management
- **Health Check**: Built-in health monitoring endpoint

## 📁 Project Structure

```
ds-soa-gen-poc/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application entry point
│   ├── config.py        # Configuration management
│   ├── database.py      # Database connection and operations
│   └── api/
│       ├── __init__.py
│       └── soa_filter.py # SOA filter endpoints
├── config/
│   └── config.yaml      # Application configuration
├── scripts/
│   └── test_db.py       # Database connection test script
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ds-soa-gen-poc
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure database**
   - Copy `config/config.yaml.example` to `config/config.yaml`
   - Update Oracle database credentials

4. **Test database connection**
   ```bash
   python scripts/test_db.py
   ```

## 🚀 Running the Application

### Development Mode
```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
```

### Production Mode
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## 📊 API Endpoints

- `GET /health` - Health check endpoint
- `GET /api/soa/filter` - SOA data filtering endpoint

## 🔧 Configuration

The application uses `config/config.yaml` for configuration:

```yaml
database:
  oracle:
    host: "your-oracle-host"
    port: 1521
    sid: "your-sid"
    user: "your-username"
    password: "your-password"
    schema: "your-schema"

api:
  host: "127.0.0.1"
  port: 8080
  debug: false
```

## 🧪 Testing

Test the database connection:
```bash
python scripts/test_db.py
```

## 📝 Environment Variables

You can override configuration using environment variables:
- `ORACLE_HOST`
- `ORACLE_PORT`
- `ORACLE_SID`
- `ORACLE_USER`
- `ORACLE_PASSWORD`
- `ORACLE_SCHEMA`

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Failed**
   - Verify Oracle database is running
   - Check firewall settings
   - Ensure Oracle ODBC drivers are installed

2. **Import Errors**
   - Make sure you're in the project root directory
   - Check Python path configuration

3. **Port Already in Use**
   - Change the port in config.yaml
   - Kill existing processes using the port

## 📚 Dependencies

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Polars**: Data manipulation
- **pyodbc**: Oracle database connection
- **PyYAML**: Configuration file parsing
- **Pydantic**: Data validation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License. 