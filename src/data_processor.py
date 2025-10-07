# the purpose of this file is to load raw csv data, process it, and
# #return features and labels for model training   
 
# Analogy 👨‍🍳: Think of this script as a chef performing mise en place. Before cooking, a chef prepares
# everything: they wash and chop the vegetables, measure the spices, and marinate the meat. 
# This script does the "mise en place" for your data, ensuring all ingredients are ready 
# before the "cooking" (model training) begins.

import numpy as np
import pandas as pd 
from sentence_transformers import SentenceTransformer
import os
from  dotenv import load_dotenv

## configuration 

load_dotenv()
TICKER =os.getenv('TICKER', 'AAPL')
STOCK_FILENAME = F'DATA/{TICKER}_stock_data.csv'
NEWS_FILENAME = F'DATA/{TICKER}_news_data.csv'





def _load_raw_data():

    """now we are gonna load the raw data from csv files both of them to separate 
    dataframes"""
    print("Loading raw data...")

    stock_df=pd.read_csv(STOCK_FILENAME, parse_dates=['date'])


    #here we need to parse the date column as datetime objects 
    #but price column is float by default


    news_df=pd.read_csv(NEWS_FILENAME, parse_dates=['date'])

    return stock_df, news_df







def _enginner_stock_features(stock_df):
      # in this the function we are going to create new features from the stock data
      #like moving averages and daily returns
      #and all technical indicators
      print("calaculating stock features...or technical indicators")
      stock_df.set_index('date', inplace=True)
      stock_df['dialy_return'] = stock_df['close'].pct_change()
      #here we are calculating the daily return as percentage change in closing price
      #and in pct uses loops internally so its not vectorized
      
      #moving averages
      stock_df['moving_average_7']=stock_df['close'].rolling(window=7).mean()
      stock_df['moving_average_21']=stock_df['close'].rolling(window=21).mean()
      stock_df.dropna(inplace=True)
      return stock_df












def _engineer_news_features(news_df):
     
    """this function will convert the news headlines into numerical features using
    sentence transformers a large language model pretrained in encoding sentences 
    into vectors or ml embeddings """


    print("generating news features using llm embeddings...")



    model = SentenceTransformer('all-MiniLM-L6-v2')


    #here we are using a pretrained model from sentence transformers library
    #this model is small and fast and gives good results for sentence embeddings
    #we can also use other models like 'paraphrase-MiniLM-L6-v2' or 'distilbert-base-nli-stsb-mean-tokens'
    #but they are larger and slower as this is a mini project 

    #convert headlines to embeddings

    news_df['embedding'] = list(model.encode(news_df['title'].astype(str).tolist(), show_progress_bar=True))
    #here we are converting the headlines to embeddings using the model
    #and storing the embeddings in a new column in the dataframe

    daily_embeddings = news_df.groupby('publishedAt')['embedding'].apply(np.mean).reset_index()
    #here we are grouping the embeddings by date and taking the mean of the embeddings for each date
    #this will give us a single embedding for each date
    daily_embeddings.rename(columns={'publishedAt': 'Date'}, inplace=True)
    return daily_embeddings









def load_and_process_data():
     """this function will load the raw data, process it and return the features and labels for model training"""
     #load raw data
     stock_df, news_df = _load_raw_data()

     #engineer stock features for each data set 
     stock_df = _enginner_stock_features(stock_df)
     daily_embeddings = _engineer_news_features(news_df)
        #merge stock features with news embeddings on date


     final_df = pd.merge(stock_df, daily_embeddings , on='date', how='inner')

     final_df.dropna(inplace=True)
     #here we are merging the stock features with the news embeddings on date
     #and dropping any rows with missing values

     


















