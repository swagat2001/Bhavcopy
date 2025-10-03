import requests

url = "https://www1.nseindia.com/content/equities/EQUITY_L.csv"
headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9",
}

response = requests.get(url, headers=headers)
if response.status_code == 200:
    with open("EQUITY_L.csv", "wb") as f:
        f.write(response.content)
    print("EQUITY_L.csv downloaded successfully!")
else:
    print(f"Failed to download. Status code: {response.status_code}")
