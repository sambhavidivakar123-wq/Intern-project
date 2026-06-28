import requests
import pandas as pd

# API URL
url = "https://api.mfapi.in/mf/125497"

# Download data
response = requests.get(url)

# Convert JSON to Python dictionary
data = response.json()

# Extract NAV history
nav_data = data["data"]

# Convert to DataFrame
df = pd.DataFrame(nav_data)

# Save as CSV
df.to_csv("data/raw/HDFC_Top100_NAV.csv", index=False)

print("CSV file created successfully!")
