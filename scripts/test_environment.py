import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Retrieve the API key
api_key = os.getenv("FORTYGUARD_API_KEY")

# Check whether the API key is available
if api_key:
    print("FortyGuard API key loaded successfully!")
else:
    raise ValueError("API key not found. Check your .env file.")