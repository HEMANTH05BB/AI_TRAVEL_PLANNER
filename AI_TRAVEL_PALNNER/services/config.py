"""
Config loader for API keys from .env or environment variables.
"""
import os
from dotenv import load_dotenv

# Load .env file if present
load_dotenv()

AMADEUS_API_KEY = os.getenv('AMADEUS_API_KEY')
AMADEUS_API_SECRET = os.getenv('AMADEUS_API_SECRET')
AVIATIONSTACK_API_KEY = os.getenv('AVIATIONSTACK_API_KEY')
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
