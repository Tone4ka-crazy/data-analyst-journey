import pandas as pd
from clean_sales import clean_sales

raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
df = clean_sales(raw_df)
customers = pd.read_csv("C:/Users/User/Downloads/customers.csv")

df['day_name'] = df['order_date'].dt.day_name()
most_orders = df['day_name'].value_counts()
biggest_revenue = df.groupby('day_name')['revenue'].sum().sort_values(ascending=False)

revenue_per_week = df.set_index("order_date").resample("W")["revenue"].sum()

first_order = df.groupby('customer_id')['order_date'].min().reset_index(name="first_order_date")
full_table = pd.merge(first_order, customers[["customer_id", "signup_date"]], how="left", on="customer_id")
full_table['signup_date'] = pd.to_datetime(full_table['signup_date'])
full_table["days_to_first_order"] = (full_table["first_order_date"] - full_table["signup_date"]).dt.days

if __name__ == "__main__":
    print(f'The most orders were on {most_orders.idxmax()} - {most_orders.max()}')
    print(f'The biggest revenue were on {biggest_revenue.idxmax()} - {biggest_revenue.max()} UAH')
    print("\nWeekly revenue:\n", revenue_per_week)
    print('\n Average days to first order:\n', full_table["days_to_first_order"].mean().round(1))
    print('\n Negative purchases \n', (full_table["days_to_first_order"] < 0).sum())
    print('\n Same day purchases \n', (full_table["days_to_first_order"] == 0).sum())



