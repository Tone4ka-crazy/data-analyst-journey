
import pandas as pd
from clean_sales import clean_sales

raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
sales = clean_sales(raw_df)
customers = pd.read_csv("C:/Users/User/Downloads/customers.csv")
products = pd.read_csv("C:/Users/User/Downloads/products.csv")
pd.set_option('display.max_columns', None)

inner_merge = pd.merge(sales, customers, how="inner", on="customer_id", indicator=True)
left_merge = pd.merge(sales, customers, how="left", on="customer_id", indicator=True)

# With inner merge - 193, with left merge - 202 columns. They are different because with inner we merge only rows where the key exists in both tables,
# but with left we merge all rows from the left table + matching data from the right

merge_customers = pd.merge(customers, sales, how="left", on="customer_id")
without_sales = merge_customers.loc[merge_customers["order_date"].isna()]

sales["product"] = sales["product"].str.strip().str.title()
products["product"] = products["product"].str.strip().str.title()
sales_with_cost = pd.merge(sales, products[["product", "cost_price"]], how="left", on="product")
sales_with_cost['profit'] = sales_with_cost['revenue'] - sales_with_cost['quantity'] * sales_with_cost['cost_price']
category_profit = sales_with_cost.groupby("category").agg(profit_category=("profit", "sum"), revenue_category=("revenue", "sum"))
category_profit = category_profit.sort_values("profit_category", ascending=False)
category_profit['margin'] = ((category_profit['profit_category'] / category_profit['revenue_category']) * 100).round(2)


if __name__ == "__main__":
    print("Inner merge rows:", len(inner_merge))
    print("Left merge rows:", len(left_merge))
    print("\nCustomers without orders:\n", without_sales[customers.columns])
    print("\nMissing cost_price rows:", sales_with_cost["cost_price"].isna().sum())
    print("\nCategory profit & margin:\n", category_profit)