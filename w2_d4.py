
import pandas as pd

def clean_sales(df):
    df = df.copy()
    for col in ["quantity", "unit_price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["quantity", "unit_price"]).drop_duplicates(subset="order_id")
    df['city'] = df['city'].str.strip().str.title()
    df["revenue"] = df["quantity"] * df["unit_price"]
    df['order_date'] = pd.to_datetime(df['order_date'])
    return df


if __name__ == '__main__':
    raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
    df = clean_sales(raw_df)
    assert len(df) == 189, f"Expected 189 rows, got {len(df)}"
    print("Passed! Cleaned shape:", df.shape)



