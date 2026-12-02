import requests
import pandas as pd 
from datetime import datetime, timezone
from pathlib import Path

URL = "https://data.brisbane.qld.gov.au/api/explore/v2.1/catalog/datasets/traffic-data-at-intersection/records"
params = {"limit": 100}

response = requests.get(URL, params=params, timeout=15)
response.raise_for_status() #stop script if returns an error

# extract the result and convert it into a dataframe
data = response.json()
df = pd.DataFrame(data["results"])

# stamp the date the data was pulled
df["fetched_at_utc"] = datetime.now(timezone.utc)

print(df.head())

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
file_path = output_dir / f"traffic_{timestamp}.parquet"
df.to_parquet(file_path, index=False)

print(f"Saved to {file_path}")