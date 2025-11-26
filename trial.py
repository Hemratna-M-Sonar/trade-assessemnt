class Test:
    def __init__(self):
        self.val = 0

    def add_val(self, n):
        self.val = n

class Portfolio:
    def __init__(self):
        self.d = {}
    
    def add_entry(self, ticker, obj):
        self.d[ticker] = obj 
    
    def show_entry(self, ticker):
        print(f"{ticker} : {self.d[ticker].val}")

    def show_portfolio(self):
        for k, v in self.d.items():
            print(f"{k} : {v.val}")

t = Test() 

t2 = Test()


t.add_val(10)
t2.add_val(20)

p = Portfolio()
p.add_entry("TCS", t)
p.add_entry("Wipro", t2)

p.show_entry("TCS")

t.add_val(100)
p.show_entry("TCS")

