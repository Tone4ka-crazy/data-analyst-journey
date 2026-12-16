import pandas as pd
from w2_d4 import clean_sales

raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
df = clean_sales(raw_df)

total_revenue = df['revenue'].sum()

category_revenue = df.groupby('category')['revenue'].sum()
biggest_category = category_revenue.idxmax()
biggest_cat_revenue = category_revenue.max()


cities_rank = df.groupby('city')['revenue'].sum().sort_values(ascending=False)

month_revenue = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
best_month = month_revenue.idxmax()
best_mon_revenue = month_revenue.max()

top_5customers = df.groupby('customer_id')['revenue'].sum().nlargest(5)

average_order_value = round(df['revenue'].mean(),2)

if __name__ == '__main__':
    print('Total revenue:', total_revenue)
    print('Revenue by category:', category_revenue)
    print(f'Biggest category: {biggest_category} with revenue: {biggest_cat_revenue}')
    print('Cities rank:', cities_rank)
    print('Monthly revenue:', month_revenue)
    print(f'Best month: {best_month} with revenue: {best_mon_revenue}')
    print('Top 5 customers:', top_5customers)
    print('Average order value:', average_order_value)

