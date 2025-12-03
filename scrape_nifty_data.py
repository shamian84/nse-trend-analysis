import requests
import pandas as pd
import time

def get_session():
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.nseindia.com/"
    })

    session.get("https://www.nseindia.com", timeout=5)
    return session


def fetch_nifty50_list(session):
    url = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"
    response = session.get(url, timeout=5)
    data = response.json()
    symbols = [item["symbol"] for item in data["data"]]
    return symbols


def fetch_intraday_data(session, symbol):
    url = f"https://www.nseindia.com/api/quote-equity?symbol={symbol}"
    response = session.get(url, timeout=5)
    data = response.json()

    ltp = data["priceInfo"]["lastPrice"]
    volume = data["preOpenMarket"]["totalTradedVolume"]
    return ltp, volume


def main():
    print("Starting session...")
    session = get_session()

    print("Fetching NIFTY 50 list...")
    symbols = fetch_nifty50_list(session)
    print("Total symbols:", len(symbols))

    print("Fetching intraday data for each stock...")
    rows = []

    for symbol in symbols:
        try:
            ltp, volume = fetch_intraday_data(session, symbol)
            rows.append([symbol, ltp, volume])
            print("Fetched:", symbol)
            time.sleep(1) 
        except Exception as e:
            print("Error fetching", symbol, "-", e)

    df = pd.DataFrame(rows, columns=["Symbol", "LTP", "Volume"])
    df.to_csv("intraday_data.csv", index=False)
    print("Saved -> intraday_data.csv")


if __name__ == "__main__":
    main()
