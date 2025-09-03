# Financial Institutions Finder

A Python command-line tool to find all fiscal institutions in the United States, including:
- Banks (registered with FDIC)
- Credit Unions (registered with NCUA)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main script:
```bash
python main.py
```

The tool will prompt you for:
1. **Institution type**: Choose between "banks" or "credit unions"
2. **Output method**: Choose between "database" or "file"
3. **Connection details**: 
   - For database: username and password
   - For file: file path (optional, defaults to current directory)

## Output Formats

- **Database**: Saves to SQLite database (`financial_institutions.db`)
- **File**: Saves as CSV (default) or JSON based on file extension

## Data Sources

- **Banks**: FDIC API (https://banks.data.fdic.gov/api/)
- **Credit Unions**: NCUA API (https://mapping.ncua.gov/api/)

## Project Structure

- `main.py` - Main interactive script
- `banks_fetcher.py` - FDIC banks data fetcher
- `credit_unions_fetcher.py` - NCUA credit unions data fetcher
- `database_handler.py` - Database operations
- `file_handler.py` - File operations