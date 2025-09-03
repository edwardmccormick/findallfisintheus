"""
File Handler
Handles saving financial institution data to files (CSV, JSON)
"""

import os
import pandas as pd
import json


def save_to_file(data, institution_type, file_path):
    """
    Save financial institution data to file
    Supports CSV and JSON formats based on file extension
    """
    # Create filename if only directory provided
    if os.path.isdir(file_path) or not os.path.splitext(file_path)[1]:
        filename = f"{institution_type.lower().replace(' ', '_')}.csv"
        full_path = os.path.join(file_path, filename)
    else:
        full_path = file_path
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(full_path) if os.path.dirname(full_path) else '.', exist_ok=True)
    
    try:
        # Determine file format from extension
        _, ext = os.path.splitext(full_path)
        ext = ext.lower()
        
        if ext == '.json':
            # Save as JSON
            with open(full_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        else:
            # Default to CSV
            if not ext:
                full_path += '.csv'
            
            df = pd.DataFrame(data)
            df.to_csv(full_path, index=False, encoding='utf-8')
        
        print(f"Successfully saved {len(data)} {institution_type} to file: {full_path}")
        
    except Exception as e:
        raise Exception(f"Failed to save to file: {e}")