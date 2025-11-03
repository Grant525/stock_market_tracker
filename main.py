import requests as r
import json 
import pandas as pd 
from bs4 import BeautifulSoup

#Create list of company symbols on S&P500
#Update Url with new company before 
#Could set a time break between request to not go past request max 
def get_symbols():
    symbol_url = "https://www.nerdwallet.com/article/investing/sp-500-companies"
    page = r.get(symbol_url)
    soup = BeautifulSoup(page.text, "html.parser")
    symbol_data = soup.find_all("p")
    return symbol_data

def get_cleaned_data(symbol_data):
    symbols = []
    odd = True
    for i in range(len(symbol_data) - 1):
        i+=1
        odd = not odd
        if i < 21: 
            continue 
        if odd == True:
            symbols.append(symbol_data[i])
    clean_symbols = [symbol.get_text(strip=True) for symbol in symbols ]
    return clean_symbols

def get_symbol(clean_symbol, index):
    return clean_symbol[index]
    
def get_company_data(symbol):
    stock_url = f"https://www.alphavantage.co/query?function=TIME_SERIES_WEEKLY&symbol={symbol}&apikey=4WV8T6H8YH9AT2LL"
    response = r.get(stock_url)
    txt_data = response.text 
    data = response.json()
    return data
    #api-key - 5ZF7YVKG9YDCRD

def create_data_frame(data, rows, symbols):
    df = pd.DataFrame(data, collumns = symbols )
    return df

def main():
    symbols = get_symbols()
    cleaned_symbols = get_cleaned_data(symbols)
    rows = []
    for i in range(499):
        symbol = get_symbol(cleaned_symbols, i)
        data = get_company_data(symbol)
        rows.append(data)
    df = create_data_frame(data, rows, symbols)
    print(df)

main()