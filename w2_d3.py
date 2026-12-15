import pandas as pd

df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
pd.set_option('display.max_columns', None)

lviv_orders = df.loc[df['city'].str.strip().str.title() == 'Lviv']

electronics_orders = df.loc[(df['category'].str.strip().str.title() == 'Electronics') & (df['quantity'] >= 3)]

def city_orders(target_cities):
    mask = df['city'].str.strip().str.title().isin(target_cities)
    return df.loc[mask]

expensive_5orders = (df.groupby('product')['unit_price'].max().nlargest(5))

orders_by_city = df['city'].str.strip().str.title().value_counts()
# before cleaning, city names were with different casing and spacing

if __name__ == '__main__':
    print(lviv_orders)
    print(electronics_orders)
    print(city_orders(['Kyiv', 'Odesa']))
    print(expensive_5orders)
    print(orders_by_city)




