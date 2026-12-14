'''Using your clean data, answer these questions in week01/sales_report.ipynb:
What is the total revenue?
What is the revenue by category, and which category is biggest?
How do the cities rank by revenue?
What is the revenue by month, and which month was best?
Who are the top 5 customers by spend?
What is the average order value?'''

from day4 import clean_sales
from day3 import get_revenue

def get_total_revenue(sales):
    return sum((row['quantity'] * row['unit_price']) for row in sales)

def revenue_by_city(sales):
    city_revenue = {}
    for sale in sales:
        category = sale['city']
        if category not in city_revenue:
            city_revenue[category] = 0
        city_revenue[category] += sale['quantity'] * sale['unit_price']
    return sorted(city_revenue.items(), key=lambda item: item[1], reverse=True)

def revenue_by_month(sales):
    month_revenue = {}
    for sale in sales:
        category = sale['order_date'][:7]
        if category not in month_revenue:
            month_revenue[category] = 0
        month_revenue[category] += sale['quantity'] * sale['unit_price']
    return month_revenue

def top_customers(sales):
    top_customers = {}
    for sale in sales:
        category = sale['customer_id']
        if category not in top_customers:
            top_customers[category] = 0
        top_customers[category] += sale['quantity'] * sale['unit_price']
    return sorted(top_customers.items(), key=lambda item: item[1], reverse=True)[:5]

if __name__ == '__main__':
    path = 'C:/Users/User/Downloads/sales.csv'
    cleaned_data = clean_sales(path)
    total = get_total_revenue(cleaned_data)
    print('The total revenue:', total)
    category_revenue = get_revenue(cleaned_data)
    month_revenue = revenue_by_month(cleaned_data)
    print('The category revenue:', category_revenue)
    print('The biggest category', max(category_revenue, key=category_revenue.get))
    print('Revenue by city:', revenue_by_city(cleaned_data))
    print('Revenue by month:', month_revenue)
    print('The best month was:', max(month_revenue, key=month_revenue.get))
    print('TOP-5 customers:', top_customers(cleaned_data))
    print(f'Average revenue: {total / len(cleaned_data):.2f}')