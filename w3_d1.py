
import pandas as pd
from clean_sales import clean_sales

raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
df = clean_sales(raw_df)

category_summary = df.groupby("category").agg(orders=("order_id", "count"), revenue=("revenue", "sum"), avg_order=("revenue", "mean"))

two_columns_summary = df.groupby(["city", "category"]).agg(revenue=("revenue", "sum")).sort_values(["city", "revenue"], ascending=[True, False])

two_columns_summary_reset = two_columns_summary.reset_index()

unique_customers = df.groupby("city")["customer_id"].nunique()

unique_customers2 = df.groupby("city").agg(unique_customer=("customer_id", "nunique"))

if __name__ == "__main__":
    print("Category summary:\n", category_summary.round(2))
    print("\nCity & category revenue:\n", two_columns_summary_reset)
    print("\nUnique customers per city:\n", unique_customers)





