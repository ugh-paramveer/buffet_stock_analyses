# ============================================================
# YFINANCE CHEAT SHEET
# ============================================================
import yfinance as yf

# --- SETUP ---
ticker = yf.Ticker("KO")       # KO = Coca-Cola, AAPL = Apple etc.


# ============================================================
# 1. FINANCIAL STATEMENTS
# ============================================================
ticker.financials              # income statement (annual)
ticker.quarterly_financials    # income statement (quarterly)
ticker.balance_sheet           # balance sheet (annual)
ticker.quarterly_balance_sheet # balance sheet (quarterly)
ticker.cashflow                # cash flow statement (annual)
ticker.quarterly_cashflow      # cash flow statement (quarterly)


# ============================================================
# 2. KEY ROWS YOU'LL USE
# ============================================================

# from financials (income statement)
ticker.financials.loc["Diluted EPS"]         # EPS
ticker.financials.loc["Total Revenue"]       # revenue
ticker.financials.loc["Net Income"]          # net income
ticker.financials.loc["Operating Income"]    # operating income

# from balance_sheet
ticker.balance_sheet.loc["Stockholders Equity"]   # book value
ticker.balance_sheet.loc["Total Debt"]            # total debt
ticker.balance_sheet.loc["Cash And Cash Equivalents"]

# from cashflow
ticker.cashflow.loc["Free Cash Flow"]        # free cash flow


# ============================================================
# 3. STOCK PRICE DATA
# ============================================================
ticker.history(period="1y")    # last 1 year daily prices
ticker.history(period="5y")    # last 5 years
ticker.history(period="max")   # all available history

# period options: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, max
# returns a DataFrame with: Open, High, Low, Close, Volume


# ============================================================
# 4. COMPANY INFO
# ============================================================
ticker.info                          # big dict of everything
ticker.info["currentPrice"]          # current stock price
ticker.info["trailingPE"]            # P/E ratio
ticker.info["marketCap"]             # market cap
ticker.info["dividendYield"]         # dividend yield
ticker.info["sector"]                # e.g. "Consumer Defensive"
ticker.info["longBusinessSummary"]   # company description


# ============================================================
# 5. EXTRACTING A ROW — ALWAYS SAME PATTERN
# ============================================================
fins   = ticker.financials
row    = fins.loc["Diluted EPS"]   # select row by name
row    = row.dropna()              # remove NaN (empty) values
row    = row.sort_index()          # sort oldest → newest
values = [round(float(v), 2) for v in row.values]  # clean list


# ============================================================
# 6. FINDING ROW NAMES (when you don't know the exact name)
# ============================================================
print(ticker.financials.index)      # all row names in income stmt
print(ticker.balance_sheet.index)   # all row names in balance sheet
print(ticker.cashflow.index)        # all row names in cashflow


# ============================================================
# 7. MULTIPLE TICKERS AT ONCE
# ============================================================
tickers = yf.Tickers("KO AAPL MSFT")
tickers.tickers["KO"].financials    # access individual ticker
tickers.download("KO AAPL", period="1y")  # price history for both


# ============================================================
# 8. COMMON ERRORS & FIXES
# ============================================================

# KeyError → row name is wrong
# fix: print(ticker.financials.index) to see exact names

# NaN values → company didn't report that year
# fix: use .dropna() to remove them

# Empty DataFrame → ticker symbol wrong or delisted
# fix: double check symbol on finance.yahoo.com

# numpy.float64 → yfinance returns numpy numbers not plain floats
# fix: wrap with float(v) when extracting values
