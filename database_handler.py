"""
Database Handler
Handles saving financial institution data to multiple database types
"""

import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text


def get_connection_string(db_type, username, password, host='localhost', database='financial_institutions'):
    """Generate connection string based on database type"""
    if db_type == 'sqlite':
        return f'sqlite:///{database}.db'
    elif db_type == 'mysql':
        return f'mysql+pymysql://{username}:{password}@{host}/{database}'
    elif db_type == 'postgresql':
        return f'postgresql://{username}:{password}@{host}/{database}'
    elif db_type == 'mssql':
        return f'mssql+pyodbc://{username}:{password}@{host}/{database}?driver=ODBC+Driver+17+for+SQL+Server'
    else:
        raise ValueError(f"Unsupported database type: {db_type}")


def get_create_table_sql(db_type):
    """Get database-specific CREATE TABLE SQL"""
    if db_type == 'sqlite':
        return '''
        CREATE TABLE IF NOT EXISTS financial_institutions (
            id TEXT PRIMARY KEY,
            name TEXT,
            type TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            zip_code TEXT,
            website TEXT
        )
        '''
    elif db_type in ['mysql', 'postgresql']:
        return '''
        CREATE TABLE IF NOT EXISTS financial_institutions (
            id VARCHAR(50) PRIMARY KEY,
            name VARCHAR(255),
            type VARCHAR(50),
            address VARCHAR(255),
            city VARCHAR(100),
            state VARCHAR(10),
            zip_code VARCHAR(20),
            website VARCHAR(255)
        )
        '''
    elif db_type == 'mssql':
        return '''
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='financial_institutions' AND xtype='U')
        CREATE TABLE financial_institutions (
            id NVARCHAR(50) PRIMARY KEY,
            name NVARCHAR(255),
            type NVARCHAR(50),
            address NVARCHAR(255),
            city NVARCHAR(100),
            state NVARCHAR(10),
            zip_code NVARCHAR(20),
            website NVARCHAR(255)
        )
        '''


def save_to_database(data, institution_type, db_type, username=None, password=None, host='localhost'):
    """
    Save financial institution data to database
    Supports SQLite, MySQL, PostgreSQL, and MSSQL
    """
    try:
        # Create connection string
        conn_str = get_connection_string(db_type, username, password, host)
        
        # Create engine
        engine = create_engine(conn_str)
        
        # Create table
        create_sql = get_create_table_sql(db_type)
        with engine.connect() as conn:
            conn.execute(text(create_sql))
            conn.commit()
        
        # Convert data to DataFrame
        df = pd.DataFrame(data)
        
        # Save to database
        df.to_sql('financial_institutions', engine, if_exists='append', index=False)
        
        print(f"Successfully saved {len(data)} {institution_type} to {db_type} database")
        
    except Exception as e:
        raise Exception(f"Failed to save to database: {e}")