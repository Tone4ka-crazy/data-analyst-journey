from day4 import clean_sales

def get_total_revenue(sales):
    return sum((row['quantity'] * row['unit_price']) for row in sales)

def group_revenue(sales, key_func):
    totals = {}
    for sale in sales:
        group = key_func(sale)
        if group not in totals:
            totals[group] = 0
        totals[group] += sale['quantity'] * sale['unit_price']
    return totals

if __name__ == '__main__':
    path = 'C:/Users/User/Downloads/sales.csv'
    cleaned_data = clean_sales(path)
    total = get_total_revenue(cleaned_data)
    category_rev = group_revenue(cleaned_data, lambda sale: sale['category'])
    biggest_category = sorted(category_rev.items(), key=lambda x: x[1], reverse=True)[0]
    city_rev = group_revenue(cleaned_data, lambda sale: sale['city'])
    ranked_city_rev = sorted(city_rev.items(), key=lambda x: x[1], reverse=True)
    month_rev = group_revenue(cleaned_data, lambda sale: sale['order_date'][:7])
    best_month_rev = sorted(month_rev.items(), key=lambda x: x[1], reverse=True)[0]
    customer_rev = group_revenue(cleaned_data, lambda sale: sale['customer_id'])
    top5_customers = sorted(customer_rev.items(), key=lambda x: x[1], reverse=True)[:5]

    print('The total revenue:', total)
    print('The category revenue:', category_rev)
    print('The biggest category', biggest_category)
    print('Revenue by city:', ranked_city_rev)
    print('Revenue by month:', month_rev)
    print('The best month was:', best_month_rev)
    print('TOP-5 customers:', top5_customers)
    print(f'Average revenue: {total / len(cleaned_data):.2f}')


