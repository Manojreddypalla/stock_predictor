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


def get_stock_data(ticker,start_date,end_date):
    """downloads stock data and saves it to a csv file..."""
    print(f"downloading{ticker}stock data from {start_date} to {end_date}")
    stock=yf.Ticker(ticker)
    df=stock.history(start=start_date , end=end_date)
    df.to_csv(STOCK_FILENAME)
    print(f"saved to {STOCK_FILENAME}")



def get_news_data(query,start_date,end_date):
    """getting news headlines and saving them to a csv file... """

     # --- 1. SAFETY CHECK ---


    if NEWS_API_KEY is None or NEWS_API_KEY == 'put_your_api_key_here':
        raise ValueError("NEWS_API_KEY is not set. Please set it in the .env file.")
        return 


    # --- 2. FETCH DATA FROM API ---

    print(f"getting headlines about {query} from {start_date} to {end_date}")
    newsapi=NewsApiClient(api_key=NEWS_API_KEY)
    all_articles=newsapi.get_everything(q=query,
                                    language='en',
                                    from_param=start_date,
                                    to=end_date,
                                    sort_by='publishedAt')
    
      # --- 3. EXTRACT AND CLEAN THE DATA ---
    # The API returns a lot of info (author, description, etc.). We only need the
    # title and publication date. This loop creates a new, cleaner list.
           
    artical_date_and_headlines=[]
    for artical in all_articles['articles']:
        artical_date_and_headlines.append({
            'publishedAt':artical['publishedAt'],
            'title':artical['title']
            })
    df=pd.DataFrame(artical_date_and_headlines)


     # --- 4. PREPARE DATA FOR MERGING ---
    # CRITICAL STEP: The API provides a full timestamp (YYYY-MM-DDTHH:MM:SSZ),
    # but our stock data is just a date (YYYY-MM-DD). We must make them match!
    # This line converts the timestamp to just a date, which prevents errors later.

    df['publishedAt'] = pd.to_datetime(df['publishedAt']).dt.date# Convert to date only



 # --- 5. SAVE THE FINAL RESULT ---
    # Save the cleaned DataFrame to a CSV file.
    # 'index=False' prevents pandas from writing an extra column with row numbers (0, 1, 2...).

    df.to_csv(NEWS_FILENAME, index=False)
    print(f"news head lines with dates saved to {NEWS_FILENAME}")


      
if __name__=="__main__":

    end_date=datetime.now()
    start_date=end_date - timedelta(days=365)

     # Convert the dates into the string format the APIs expect (YYYY-MM-DD)
    start_str = start_date.strftime('%Y-%m-%d')
    end_str = end_date.strftime('%Y-%m-%d')


    print(f"collecting data for {TICKER} between {start_str} and {end_str}")

get_stock_data(TICKER,start_str,end_str)
get_news_data(TICKER,start_str,end_str)

print("data collection complete")

