"""
FDIC Banks Data Fetcher
Fetches all FDIC-registered banks in the United States
"""

import requests
import pandas as pd


def fetch_banks():
    """
    Fetch all FDIC-registered banks from the FDIC API
    Returns: List of dictionaries containing bank data
    """
    # FDIC API endpoint for all active institutions
    API_URL = "https://banks.data.fdic.gov/api/institutions"
    
    params = {
        'filters': 'ACTIVE:1',  # Only active institutions
        'fields': 'NAME,CERT,ADDRESS,CITY,STALP,ZIP,WEBADDR',
        'limit': 10000,
        'format': 'json'
    }
    
    print("Fetching data from FDIC API...")
    
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        
        raw_data = response.json()['data']
        
        # Convert to standardized format
        banks = []
        for item in raw_data:
            bank_data = item['data']
            banks.append({
                'id': bank_data.get('CERT'),
                'name': bank_data.get('NAME'),
                'type': 'Bank',
                'address': bank_data.get('ADDRESS'),
                'city': bank_data.get('CITY'),
                'state': bank_data.get('STALP'),
                'zip_code': bank_data.get('ZIP'),
                'website': bank_data.get('WEBADDR')
            })
        
        return banks
        
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch bank data: {e}")
    except KeyError as e:
        raise Exception(f"Unexpected API response format: {e}")