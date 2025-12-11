import pandas as pd

def clean_and_report(csv_path: str) -> None:
    df = pd.read_csv(csv_path)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    price_cols = ["open", "high", "low", "close"]
    for col in price_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["volume"] = pd.to_numeric(df["volume"], errors="coerce").fillna(0)

    df = df.dropna(subset=price_cols)

    wrong_range = df[df["high"] < df["low"]]
    if not wrong_range.empty:
        print("Rows with high < low found:")
        print(wrong_range)
        df = df[df["high"] >= df["low"]]

    grouped = df.groupby("symbol")["close"].agg(["mean", "std"])
    print(grouped)

    most_volatile = grouped["std"].idxmax()
    print(f"\nMost volatile stock: {most_volatile}")

if __name__ == "__main__":
    clean_and_report("stocks.csv")