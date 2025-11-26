from fastapi import FastAPI, Body, Request, Response, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Ticker:

    def __init__(self, name, shares, price, avg):
        self.ticker_name = name
        self.__ticker_price = price
        self.__shares = shares
        self.__average_buy_price = avg

    def calculate_average(self, new_price = 0, new_count = 0):
        previous = self.get_share() * self.get_average()
        new = previous + (new_price*new_count)
        avg = new/(self.get_share() + new_count)

        self.__average_buy_price = avg

    def add_share(self, n):
        self.__shares += n

    def remove_share(self, n):
        self.__shares -= n
        
    def get_share(self):
        return self.__shares

    def get_average(self):
        return self.__average_buy_price
    
    def get_current_price(self):
        return self.__ticker_price
    
    def set_ticker_price(self, price):
        self.__ticker_price = price

class Portfolio:
    def __init__(self):
        self.__data = {}

    def get_portfolio(self):
        return self.__data
    
    def set_entry(self, ticker, obj):
        self.__data[ticker] = obj

    def is_ticker_present(self, ticker):
        return ticker in self.__data
    
    def get_ticker(self, ticker):
        if not self.is_ticker_present(ticker):
            raise HTTPException(status_code=404, detail=f"info about {ticker} not found")
        return self.__data[ticker]

    def show_entry(self, ticker):
        return f"{ticker} : {self.__data[ticker].get_share()}@{self.__data[ticker].get_average()}"

    

class Payload(BaseModel):
    ticker: str
    price: float
    shares: int 
    trade_type: str 

p = Portfolio()

@app.get("/")
def root():
    return {"message": "App running"}

@app.post("/add-trade")
def add_trade(obj: Payload = Body(...)):
    if obj.trade_type == "Buy":
        if not p.is_ticker_present(obj.ticker):
            new = Ticker(obj.ticker, obj.shares, obj.price, obj.price)
            p.set_entry(obj.ticker, new)

        else:
            ticker = p.get_ticker(obj.ticker)
            ticker.calculate_average(obj.price, obj.shares)
            ticker.add_share(obj.shares)
            ticker.set_ticker_price(obj.price)
        return {"message": f"{obj.shares} shares bought for {obj.ticker}"}
    else:
        if not p.is_ticker_present(obj.ticker):
            raise HTTPException(status_code=404, detail=f"info about {obj.ticker} is not found")
        ticker = p.get_ticker(obj.ticker)
        ticker.remove_share(obj.shares)
        ticker.set_ticker_price(obj.price)
        return {"message": f"{obj.shares} shares sold for {obj.ticker}"}

@app.get("/fetch-holings")
def fetch_holdings():
    output = ""
    data = p.get_portfolio()
    print(data)
    for ticker in data:
        output += f"{ticker}: {data[ticker].get_share()}@{data[ticker].get_average()} "
    
    print("output: ", output)
    return {"portfolio" : output}

@app.get("/fetch-records")
def fetch_records():
    cumulative = 0
    data = p.get_portfolio()
    for ticker in data:
        cumulative += (data[ticker].get_current_price() - data[ticker].get_average()) * data[ticker].get_share()
    
    return {"records": f"Rs. {cumulative}"}





