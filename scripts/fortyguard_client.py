import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Retrieve API key
API_KEY = os.getenv("FORTYGUARD_API_KEY")

# FortyGuard API configuration
BASE_URL = "https://api.fortyguard.com/v1"

# Authentication headers
HEADERS = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}
if not API_KEY:
    raise ValueError("API key not found. Check your .env file.")

print("FortyGuard API key detected successfully.")

def check_activity_status(activity_id):
    url = f"{BASE_URL}/status/{activity_id}"

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    return response.json()

def check_api_usage():
    url = f"{BASE_URL}/system/fetch-api-key-usage"

    response = requests.post(
        url,
        headers=HEADERS,
        json={"api_key": API_KEY},
        timeout=30
    )

    response.raise_for_status()

    return response.json()

if __name__ == "__main__":
    usage = check_api_usage()

    print("\nFortyGuard API connection successful!")
    print(usage)