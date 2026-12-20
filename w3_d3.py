import pandas as pd
from clean_sales import clean_sales

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
titanic = pd.read_csv(url)
pd.set_option('display.max_columns', None)

pivot_titanic = pd.pivot_table(titanic,values = 'survived', index = 'sex', columns = 'class', aggfunc='mean' )

raw_df = pd.read_csv("C:/Users/User/Downloads/sales.csv")
sales = clean_sales(raw_df)
pivot_sales = pd.pivot_table(sales, values = 'revenue', index= 'city',columns = 'category', aggfunc='sum', margins=True,margins_name="Total")

count_orders = pd.crosstab(sales['city'], sales['category'])
count_orders_pers = (pd.crosstab(sales['city'], sales['category'], normalize='index')).round(2)

if __name__ == "__main__":
    print("Survival statistics in Titanic", pivot_titanic)
    print("Revenue of categories by cities:", pivot_sales)
    print("\n Orders by city stat:\n", count_orders_pers)
