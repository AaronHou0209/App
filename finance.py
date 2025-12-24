"""
Topic : Practice Yfinance 

Authorizer: Aaron Hou
Date: ChengYu Hou 

"""

# various : period to "1d", "5d", "3mo", "6mo", "6y", "max"
# various : interval to "1m", "2m", "1h", "6wk", "1mo", "3mo"
# various : start / end that doest use period or interval various that can set up datetime 


import yfinance as yf 
import pandas as pd 


aapl = yf.Ticker("AAPL")
print("aapl:", aapl)

# history to downloand the period/interview data and donwload has same function 
aapl_historical = aapl.history(start = "2025-12-02", end="2025-12-07", interval ="1m")
print("aapl_historical : ", aapl_historical)

# in the download methon, also can add "group_by", "threads", "proxy" (default if None, but can use optional ) 
data = yf.download("AMZN AAPL GOOG", start = "2025-12-02", end="2025-12-07", group_by ="ticker")
print(data)

print(aapl.dividends)


tickers_list = ["aapl", "goog","amzn", "BAC", "BA"]
tickers_data = {}

for ticker in tickers_list:
    ticker_object = yf.Ticker(ticker)
    
    temp = pd.DataFrame.from_dict(ticker_object.info, orient = "index")
    temp.reset_index(inplace = True)
    temp.columns = ["Atrribute", "Recent"]
    
    tickers_data[ticker] =temp
    
print(tickers_data)