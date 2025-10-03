import yfinance as yf
import pandas as pd 
import os
from datetime import datetime, timedelta
from newsapi import NewsApiClient

# --- NEW CONFIGURATION (using .env) ---
import os
from dotenv import load_dotenv

# Find the .env file and load its variables
load_dotenv()

# Read the variables from the environment
# os.getenv() fetches the variable. The second argument is a default value.
TICKER = os.getenv('TICKER', 'AAPL') 
NEWS_API_KEY = os.getenv('NEWS_API_KEY')

# Filenames are still built dynamically from the TICKER variable
STOCK_FILENAME = f'{TICKER}_stock_data.csv'
NEWS_FILENAME = f'{TICKER}_news_headlines.csv'


