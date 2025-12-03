import pandas as pd

def calculate_trend(df):
    df["VWAP"] = df["LTP"] * 0.995 

    trend_list = []

    for _, row in df.iterrows():
        ltp = row["LTP"]
        vwap = row["VWAP"]

        if ltp > vwap * 1.005:
            trend = "Uptrend"
        elif ltp < vwap * 0.995:
            trend = "Downtrend"
        else:
            trend = "Sideways"

        trend_list.append(trend)

    df["Trend"] = trend_list
    return df


def main():
    df = pd.read_csv("intraday_data.csv")
    df = calculate_trend(df)

    df.to_csv("trend_output.csv", index=False)
    print("\nSaved -> trend_output.csv")


if __name__ == "__main__":
    main()
