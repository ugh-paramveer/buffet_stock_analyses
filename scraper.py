import yfinance as yf


class data:
    def __init__(self,ticker_symbol):
        self.ticker = yf.Ticker(ticker_symbol)
         

        
    def get_eps(self) -> list[float]:
        fins = self.ticker.financials          # the big table 
        eps_row = fins.loc["Diluted EPS"] # grab just the EPS row
        eps = eps_row.dropna()            # remove NaN values
        eps = eps.sort_index()            # oldest → newest
        return [round(float(v),2) for v in eps.values]
    
    def get_bv(self)->list[float] :
        balance = self.ticker.balance_sheet
        bv=balance.loc["Stockholders Equity"]
        bv=bv.dropna()
        bv=bv.sort_index()
        shares = self.ticker.info["sharesOutstanding"]
        return [round(float(v)/shares,2) for v in bv.values]
    def get_price(self)-> float:
        # Indian stocks sometimes return regularMarketPrice instead
        info = self.ticker.info
        # try currentPrice first, fall back to regularMarketPrice
        price = (info.get("currentPrice") or 
             info.get("regularMarketPrice") or
             info.get("previousClose"))
        if not price:
            raise ValueError(f"Could not fetch price for this ticker")
        return round(price, 2)



ko=data("KO")
print(ko.get_price())

 