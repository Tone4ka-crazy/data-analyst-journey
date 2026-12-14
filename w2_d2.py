import pandas as pd

df = pd.read_csv("C:/Users/User/Downloads/sales.csv")

# quantity has dtype float64 instead of int64
# because it contains Null and N/A values

prices = df['unit_price']

several_columns = df[['city', 'product']]

row_10_15 = df.iloc[10:15]

kyiv_orders = df.loc[df['city'] == 'Kyiv']

if __name__ == '__main__':
    print(df.shape)
    print(df.head())
    print(df.tail())
    print(df.info())
    print(df.describe())
    print(df.dtypes)
    print(prices)
    print(several_columns)
    print(row_10_15)
    print(kyiv_orders)