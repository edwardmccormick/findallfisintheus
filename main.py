#!/usr/bin/env python3
"""
Financial Institutions Finder
Find all banks (FDIC) and credit unions (NCUA) in the United States
"""

import os
import sys
from banks_fetcher import fetch_banks
from credit_unions_fetcher import fetch_credit_unions
from database_handler import save_to_database
from file_handler import save_to_file


def get_institution_choice():
    """Prompt user to choose between banks or credit unions"""
    while True:
        choice = input("Would you like to find banks or credit unions? (banks/credit unions): ").strip().lower()
        if choice in ['banks', 'bank']:
            return 'banks'
        elif choice in ['credit unions', 'credit union', 'cu']:
            return 'credit_unions'
        else:
            print("Please enter 'banks' or 'credit unions'")


def get_output_choice():
    """Prompt user to choose between database or file output"""
    while True:
        choice = input("Connect to a database or create a file? (database/file): ").strip().lower()
        if choice in ['database', 'db']:
            return 'database'
        elif choice in ['file', 'f']:
            return 'file'
        else:
            print("Please enter 'database' or 'file'")


def get_database_type():
    """Prompt user to choose database type"""
    print("\nAvailable database types:")
    print("1. SQLite (local file)")
    print("2. MySQL")
    print("3. PostgreSQL")
    print("4. Microsoft SQL Server")
    
    while True:
        choice = input("Select database type (1-4): ").strip()
        if choice == '1':
            return 'sqlite'
        elif choice == '2':
            return 'mysql'
        elif choice == '3':
            return 'postgresql'
        elif choice == '4':
            return 'mssql'
        else:
            print("Please enter a number between 1-4")


def get_database_credentials(db_type):
    """Get database connection credentials from user"""
    if db_type == 'sqlite':
        return None, None, 'localhost'
    
    user = input("Database username: ").strip()
    password = input("Database password: ").strip()
    host = input("Database host (press Enter for localhost): ").strip()
    
    if not host:
        host = 'localhost'
    
    return user, password, host


def get_file_path():
    """Get file path from user, default to current directory"""
    current_dir = os.getcwd()
    path = input(f"Pathway to create file (optional, if blank will create the file in {current_dir}): ").strip()
    
    if not path:
        return current_dir
    
    # Expand user path if needed
    return os.path.expanduser(path)


def main():
    """Main application logic"""
    print("=== Financial Institutions Finder ===")
    print()
    
    # Get user choices
    institution_type = get_institution_choice()
    output_method = get_output_choice()
    
    # Get output configuration
    if output_method == 'database':
        db_type = get_database_type()
        username, password, host = get_database_credentials(db_type)
        output_config = {'type': 'database', 'db_type': db_type, 'username': username, 'password': password, 'host': host}
    else:
        file_path = get_file_path()
        output_config = {'type': 'file', 'path': file_path}
    
    print(f"\nFetching {institution_type}...")
    
    # Fetch data based on user choice
    try:
        if institution_type == 'banks':
            data = fetch_banks()
        else:
            data = fetch_credit_unions()
        
        print(f"Successfully fetched {len(data)} {institution_type}")
        
        # Save data based on output method
        if output_config['type'] == 'database':
            save_to_database(data, institution_type, output_config['db_type'], 
                           output_config['username'], output_config['password'], output_config['host'])
        else:
            save_to_file(data, institution_type, output_config['path'])
            
        print("Operation completed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()