"""
NCUA Credit Unions Data Fetcher
Fetches all NCUA-registered credit unions in the United States
"""

import requests
import pandas as pd


def fetch_credit_unions():
    """
    Fetch all NCUA-registered credit unions from the NCUA API
    Returns: List of dictionaries containing credit union data
    """
    # NCUA API endpoint for credit union directory
    API_URL = "https://mapping.ncua.gov/api/creditUnions/search"
    
    # NCUA API requires a POST request with search parameters
    payload = {
        "searchType": "ALL",
        "activeOnly": True
    }
    
    headers = {
        'Content-Type': 'application/json'
    }
    
    print("Fetching data from NCUA API...")
    
    try:
        response = requests.post(API_URL, json=payload, headers=headers)
        response.raise_for_status()
        
        raw_data = response.json()
        
        # Convert to standardized format
        credit_unions = []
        for cu in raw_data:
            credit_unions.append({
                'id': cu.get('charterNumber'),
                'name': cu.get('cuName'),
                'type': 'Credit Union',
                'address': cu.get('physicalAddress', {}).get('address1'),
                'city': cu.get('physicalAddress', {}).get('city'),
                'state': cu.get('physicalAddress', {}).get('stateCode'),
                'zip_code': cu.get('physicalAddress', {}).get('postalCode'),
                'website': cu.get('webAddress')
            })
        
        return credit_unions
        
    except requests.RequestException as e:
        raise Exception(f"Failed to fetch credit union data: {e}")
    except KeyError as e:
        raise Exception(f"Unexpected API response format: {e}")