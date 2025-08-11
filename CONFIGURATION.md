# Configuration Guide - Python Standard .env Files

This project uses the **Python standard** configuration approach with `.env` files, which is the recommended way for Python applications.

## 📁 Configuration Files

### **Base Configuration**
- `.env` - Main configuration file (loaded automatically by Pydantic)
- `env.default` - Template file (copy to `.env` for customization)

### **Environment-Specific Configuration**
- `env.dev` - Development environment template
- `env.prod` - Production environment template (create as needed)
- `env.test` - Testing environment template (create as needed)

## 🚀 How It Works

### **1. .env File Format**
```bash
# Database Configuration
ORACLE_USER=SBGSOA
ORACLE_PASSWORD=qtr_rpt1
ORACLE_HOST=awscoreoradb01q.sbl.com
ORACLE_PORT=1721

# API Configuration
API_DEBUG=false
API_HOST=127.0.0.1
API_PORT=8080
```

### **2. Environment Variable Override**
You can override any `.env` value using environment variables:

**Windows PowerShell:**
```powershell
$env:API_DEBUG="true"
$env:LOGGING_LEVEL="DEBUG"
python app/main.py
```

**Windows Command Prompt:**
```cmd
set API_DEBUG=true
set LOGGING_LEVEL=DEBUG
python app/main.py
```

**Linux/Mac:**
```bash
export API_DEBUG=true
export LOGGING_LEVEL=DEBUG
python app/main.py
```

### **3. Configuration Loading Order**
1. **Defaults**: Hardcoded values in `app/config.py`
2. **Environment Variables**: System environment variables
3. **`.env` File**: Local configuration file (highest priority)

## 🔧 Configuration Properties

### **Database Settings**
```bash
# Primary Database (COREQA)
ORACLE_USER=SBGSOA
ORACLE_PASSWORD=qtr_rpt1
ORACLE_HOST=awscoreoradb01q.sbl.com
ORACLE_PORT=1721
ORACLE_SID=coreqa
ORACLE_SCHEMA=se2soaft

# Secondary Database (LCQUAL)
LCQUAL_USER=dbo
LCQUAL_PASSWORD=dbo
LCQUAL_HOST=awslcoradb01q.sbl.com
LCQUAL_PORT=1721
LCQUAL_SID=lcqual
LCQUAL_SCHEMA=dbo
```

### **API Settings**
```bash
API_DEBUG=false
API_HOST=127.0.0.1
API_PORT=8080
API_RELOAD=true
API_TITLE=SOA Filter API
API_VERSION=1.0.0
```

### **Logging Settings**
```bash
LOGGING_LEVEL=INFO
LOGGING_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

## 🌍 Environment-Specific Configurations

### **Development Environment**
```bash
# Copy env.dev to .env or set environment variables
API_DEBUG=true
LOGGING_LEVEL=DEBUG
```

### **Production Environment**
```bash
# Copy env.prod to .env or set environment variables
API_DEBUG=false
LOGGING_LEVEL=WARNING
API_HOST=0.0.0.0
```

### **Testing Environment**
```bash
# Copy env.test to .env or set environment variables
API_DEBUG=true
LOGGING_LEVEL=DEBUG
# Use test database
ORACLE_HOST=test-db.example.com
```

## 📝 Usage in Code

### **Accessing Configuration**
```python
from app.config import settings

# Access configuration values
api_title = settings.API_TITLE
db_host = settings.ORACLE_HOST
debug_mode = settings.API_DEBUG
```

### **Environment Variable Access**
```python
import os

# Get environment variables directly
debug = os.getenv("API_DEBUG", "false")
port = int(os.getenv("API_PORT", "8080"))
```

## 🔒 Security Best Practices

### **1. Never Commit .env Files**
```bash
# Add to .gitignore
.env
.env.local
.env.*.local
```

### **2. Use Environment Variables for Secrets**
```bash
# Set sensitive data as environment variables
export ORACLE_PASSWORD="my_secret_password"
export LCQUAL_PASSWORD="another_secret"
```

### **3. Create .env.example for Team**
```bash
# .env.example (committed to git)
ORACLE_USER=your_username
ORACLE_PASSWORD=your_password
ORACLE_HOST=your_host
```

## 🚀 Running with Different Configurations

### **Default Configuration**
```bash
python app/main.py
```

### **Development Configuration**
```bash
# Option 1: Copy env.dev to .env
Copy-Item env.dev .env
python app/main.py

# Option 2: Set environment variables
$env:API_DEBUG="true"; $env:LOGGING_LEVEL="DEBUG"; python app/main.py
```

### **Production Configuration**
```bash
# Option 1: Copy env.prod to .env
Copy-Item env.prod .env
python app/main.py

# Option 2: Set environment variables
$env:API_DEBUG="false"; $env:LOGGING_LEVEL="WARNING"; python app/main.py
```

## 📚 Python Standards vs Spring Boot

| Python Standard | Spring Boot Equivalent |
|-----------------|------------------------|
| `.env` | `application.properties` |
| `os.getenv()` | `@Value("${property}")` |
| Environment Variables | `spring.profiles.active` |
| `python-dotenv` | Spring Boot Auto-configuration |

## 🔍 Troubleshooting

### **Configuration Not Loading**
1. Check if `.env` file exists in project root
2. Verify file permissions
3. Look for syntax errors in `.env` file
4. Ensure no spaces around `=` signs

### **Environment Variables Not Working**
1. Verify environment variable names match exactly
2. Check if variables are set in the correct shell
3. Restart terminal/IDE after setting variables

### **Value Type Issues**
1. Use correct types in `app/config.py`
2. Check `.env` file values
3. Verify environment variable types

## 🎯 Quick Start

1. **Copy template**: `Copy-Item env.default .env`
2. **Customize**: Edit `.env` with your values
3. **Run**: `python app/main.py`
4. **Override**: Set environment variables as needed 