import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Retrieve the API key
API_KEY = os.getenv("FORTYGUARD_API_KEY")
print("API key loaded:", bool(API_KEY))
print("API key length:", len(API_KEY) if API_KEY else 0)

# API configuration
BASE_URL = "https://api.fortyguard.com/v1"

# Authentication headers
HEADERS = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

if not API_KEY:
    raise ValueError("API key not found. Check your .env file.")

# Define the geographical area (New York)
polygon_aoi = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [-74.0170, 40.7051],
                    [-74.0031, 40.7051],
                    [-74.0031, 40.7180],
                    [-74.0170, 40.7180],
                    [-74.0170, 40.7051]
                ]]
            }
        }
    ]
}
# Define the date and time for the heatmap
date_time = {
    "start_date": "2024-07-15",
    "start_time": "14:00",
    "filter_type": 1
}

# Combine the request data
payload = {
    "polygon_aoi": polygon_aoi,
    "date_time": date_time,
    "granularity": 100,
    "analytic_type": "tcm"
}

# Submit the heatmap request
def create_heatmap():
    url = f"{BASE_URL}/heatmap"

    response = requests.post(
    url,
    headers=HEADERS,
   json=payload,
    timeout=60
)

    print("Server response:", response.text)

    response.raise_for_status()

    return response.json()

if __name__ == "__main__":
    print("Heatmap request is ready.")
    print("Selected date:", date_time["start_date"])
    print("Selected time:", date_time["start_time"])
    print("Selected granularity:", payload["granularity"])

    try:
        result = create_heatmap()
        print("\nHeatmap API response:")
        print(result)

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)