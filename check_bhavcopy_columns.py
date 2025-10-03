"""
Check the actual column names in a Bhavcopy file
"""
import requests
import zipfile
import io
import pandas as pd

# Test with a known working date
url = "https://nsearchives.nseindia.com/content/historical/EQUITIES/2024/JAN/cm02JAN2024bhav.csv.zip"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

print(f"Fetching: {url}")
response = requests.get(url, headers=headers, timeout=30)

if response.status_code == 200:
    z = zipfile.ZipFile(io.BytesIO(response.content))
    csv_name = [n for n in z.namelist() if n.lower().endswith('.csv')][0]
    df = pd.read_csv(z.open(csv_name))
    
    print(f"\nColumns in Bhavcopy CSV:")
    print(df.columns.tolist())
    
    print(f"\nFirst few rows:")
    print(df.head())
    
    print(f"\nData types:")
    print(df.dtypes)
else:
    print(f"Failed to download. Status: {response.status_code}")