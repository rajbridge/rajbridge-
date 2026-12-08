from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/quote")
def get_quote(symbol: str = "^NSEI", angel: str = ""):
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period="5d", interval="1d")
    intraday = ticker.history(period="1d", interval="1m")

    if len(hist) >= 2:
        prev = hist.iloc[-2] if len(intraday) > 0 else hist.iloc[-1]
        today_o = float(intraday["Open"].iloc[0]) if len(intraday) > 0 else float(hist["Open"].iloc[-1])
        ltp = float(intraday["Close"].iloc[-1]) if len(intraday) > 0 else float(hist["Close"].iloc[-1])
        return {
            "prev_o": round(float(prev["Open"]), 2),
            "prev_h": round(float(prev["High"]), 2),
            "prev_l": round(float(prev["Low"]), 2),
            "prev_c": round(float(prev["Close"]), 2),
            "today_o": round(today_o, 2),
            "ltp": round(ltp, 2)
        }
    return {"error": "No data"}

