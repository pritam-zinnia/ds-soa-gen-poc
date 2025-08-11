# app/database.py
import os
import oracledb
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine, Result
from sqlalchemy.exc import SQLAlchemyError
from typing import Any, Iterable
import polars as pl
import pyodbc
from .config import settings

# DO NOT initialize Oracle client - use pure thin mode
# This avoids all Oracle client library issues

print(f"Attempting to connect to Oracle databases...")

# Try to establish Oracle connection using pyodbc
def create_oracle_connection(connection_type="primary"):
    """Create Oracle connection using pyodbc with Oracle ODBC driver"""
    
    # Use the working driver directly
    driver = "{Oracle in OraClient19Home1}"
    
    if connection_type == "primary":
        # COREQA Database
        host = settings.ORACLE_HOST
        port = settings.ORACLE_PORT
        sid = settings.ORACLE_SID
        user = settings.ORACLE_USER
        password = settings.ORACLE_PASSWORD
        print(f"Connecting to COREQA database at {host}:{port}")
    else:
        # LCQUAL Database
        host = settings.LCQUAL_HOST
        port = settings.LCQUAL_PORT
        sid = settings.LCQUAL_SID
        user = settings.LCQUAL_USER
        password = settings.LCQUAL_PASSWORD
        print(f"Connecting to LCQUAL database at {host}:{port}")
    
    print(f"Using Oracle driver: {driver}")
    
    try:
        # Build connection string
        conn_str = f"DRIVER={driver};DBQ={host}:{port}/{sid};UID={user};PWD={password}"
        
        # Attempt connection
        conn = pyodbc.connect(conn_str)
        
        # Test connection
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM DUAL")
        result = cursor.fetchone()
        cursor.close()
        
        print(f"✅ Connection successful to {connection_type} database! Test query returned: {result[0]}")
        return conn
        
    except Exception as e:
        print(f"❌ Connection failed to {connection_type} database: {e}")
        raise Exception(f"Oracle connection failed to {connection_type} database: {e}")

# Create connections
try:
    # Primary connection (COREQA)
    primary_connection = create_oracle_connection("primary")
    print("✅ Primary Oracle database connection (COREQA) established successfully!")
    
    # Secondary connection (LCQUAL)
    lcqual_connection = create_oracle_connection("lcqual")
    print("✅ Secondary Oracle database connection (LCQUAL) established successfully!")
    
    # Set engine to None since we're using raw connections
    engine = None
    
except Exception as e:
    print(f"❌ Oracle connection failed: {e}")
    print("\nTroubleshooting tips:")
    print("1. Ensure Oracle ODBC drivers are installed")
    print("2. Check if Oracle databases are accessible from this machine")
    print("3. Verify firewall settings allow connection to port 1721")
    print("4. Ensure Oracle databases are running and accepting connections")
    print("5. Check if the credentials are correct")
    print("6. Try installing Oracle Instant Client if ODBC drivers are missing")
    raise

def get_connection(connection_type="primary"):
    """Get the appropriate database connection"""
    if connection_type == "primary":
        return primary_connection
    elif connection_type == "lcqual":
        return lcqual_connection
    else:
        raise ValueError(f"Unknown connection type: {connection_type}")

def rows_to_dicts(result: Result) -> list[dict[str, Any]]:
    """Convert SQLAlchemy result to list of dictionaries"""
    # This function is now deprecated as we are using Polars
    return [dict(row) for row in result.mappings().all()]

def fetch_page(sql: str, params: dict | None, limit: int, offset: int, connection_type="primary") -> list[dict]:
    """
    Oracle 12c+: OFFSET/FETCH. If you're on 11g, see comment in router.
    """
    try:
        # Use raw connection for better parameter handling
        paginated = f"{sql} OFFSET {offset} ROWS FETCH NEXT {limit} ROWS ONLY"
        
        # Get the appropriate connection
        conn = get_connection(connection_type)
        cursor = conn.cursor()
        
        # Execute query with parameters
        if params:
            cursor.execute(paginated, params)
        else:
            cursor.execute(paginated)
        
        # Fetch results
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        
        # Close cursor
        cursor.close()
        
        # Convert to list of dictionaries
        if rows:
            return [dict(zip(columns, row)) for row in rows]
        else:
            return []
        
    except Exception as e:
        print(f"Database error in fetch_page: {e}")
        raise

def fetch_one(sql: str, params: dict | None, connection_type="primary") -> dict | None:
    """Fetch a single row from the database"""
    try:
        # Get the appropriate connection
        conn = get_connection(connection_type)
        cursor = conn.cursor()
        
        # Execute query with parameters
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        # Fetch results
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        
        # Close cursor
        cursor.close()
        
        # Return first row as dictionary
        if rows:
            return dict(zip(columns, rows[0]))
        return None
        
    except Exception as e:
        print(f"Database error in fetch_one: {e}")
        raise

def test_connection(connection_type="primary") -> bool:
    """Test if the database connection is working"""
    try:
        conn = get_connection(connection_type)
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM DUAL")
        result = cursor.fetchone()
        cursor.close()
        return True
    except Exception as e:
        print(f"Connection test failed for {connection_type}: {e}")
        return False

def test_all_connections() -> bool:
    """Test all database connections"""
    primary_ok = test_connection("primary")
    lcqual_ok = test_connection("lcqual")
    
    if primary_ok and lcqual_ok:
        print("✅ All database connections are working!")
        return True
    else:
        print("❌ Some database connections failed!")
        return False

def execute_query(sql: str, params: dict | None = None, connection_type="primary") -> pl.DataFrame:
    """Execute a query and return results as polars DataFrame"""
    try:
        # Get the appropriate connection
        conn = get_connection(connection_type)
        cursor = conn.cursor()
        
        if params:
            # Execute with parameters
            cursor.execute(sql, params)
        else:
            # Execute without parameters
            cursor.execute(sql)
        
        # Fetch results
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        
        # Close cursor
        cursor.close()
        
        # Convert to Polars DataFrame
        if rows:
            # When we have data, create DataFrame with data and schema
            try:
                result_df = pl.DataFrame(rows, schema=columns)
            except Exception as data_error:
                print(f"Warning: Could not create DataFrame with data and schema: {data_error}")
                # Fallback: create DataFrame without schema
                result_df = pl.DataFrame(rows)
        else:
            # When no data, create empty DataFrame
            if columns and len(columns) > 0:
                try:
                    # Try to create empty DataFrame with schema
                    result_df = pl.DataFrame(schema=columns)
                except Exception as schema_error:
                    print(f"Warning: Could not create empty DataFrame with schema {columns}: {schema_error}")
                    # Fallback: create completely empty DataFrame
                    result_df = pl.DataFrame()
            else:
                # No columns available, create empty DataFrame
                result_df = pl.DataFrame()
        
        return result_df
        
    except Exception as e:
        print(f"Query execution failed: {e}")
        raise
