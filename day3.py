sales_week1 = [{'order_id': 1001, 'order_date':'2026-02-21', 'customer_id': 'C038',
               'city':'Kyiv','category':'Books', 'product':'Python Crash Course', 'quantity':2,
               'unit_price':650}, {'order_id': 1002, 'order_date':'2026-01-03', 'customer_id': 'C028',
               'city':'Kharkiv','category':'Electronics', 'product':'Keyboard', 'quantity':1,
               'unit_price':980}, {'order_id': 1003, 'order_date':'2026-01-21', 'customer_id': 'C004',
               'city':'Dnipro','category':'Electronics', 'product':'Headphones', 'quantity':2,
               'unit_price':1450},{'order_id': 1004, 'order_date':'2026-03-28', 'customer_id': 'C037',
               'city':'Lviv','category':'Electronics', 'product':'Headphones', 'quantity':1,
               'unit_price':1450}, {'order_id': 1005, 'order_date':'2026-03-06', 'customer_id': 'C007',
               'city':'Kyiv','category':'Books', 'product':'Statistics 101', 'quantity':3,
               'unit_price':540}, {'order_id': 1006, 'order_date':'2026-01-19', 'customer_id': 'C028',
               'city':'Kyiv','category':'Home', 'product':'Chair', 'quantity':2,
               'unit_price':3400}, {'order_id': 1007, 'order_date':'2026-03-15', 'customer_id': 'C016',
               'city':'Odesa','category':'Books', 'product':'SQL Basics', 'quantity':4,
               'unit_price':480}, {'order_id': 1008, 'order_date':'2026-03-16', 'customer_id': 'C005',
               'city':'Odesa','category':'Electronics', 'product':'Mouse', 'quantity':1,
               'unit_price':420},{'order_id': 1009, 'order_date':'2026-01-25', 'customer_id': 'C005',
               'city':'Odesa','category':'Electronics', 'product':'Monitor', 'quantity':2,
               'unit_price':6200},{'order_id': 1010, 'order_date':'2026-02-11', 'customer_id': 'C005',
               'city':'Odesa','category':'Home', 'product':'Chair', 'quantity':2,
               'unit_price':3400}]

'''Use a list comprehension to make the list of products with a unit price above 1000.'''

unit_price_above_1000 = list(set(product['product'] for product in sales_week1 if product['unit_price'] > 1000))

'''Use a dict to get revenue (quantity × unit_price) per category.'''

def get_revenue(sales):
    revenue = {}
    for sale in sales:
        category = sale['category']
        if category not in revenue:
            revenue[category] = 0
        revenue[category] += sale['quantity'] * sale['unit_price']
    return revenue

'''Sort the orders by revenue from highest to lowest with sorted(..., key=lambda ...).'''

orders_by_revenue = sorted(sales_week1, key=lambda sale: (sale['quantity'] * sale['unit_price']), reverse=True)

'''Make a set of the unique cities.'''

unique_cities = {sale['city'] for sale in sales_week1}


if __name__ == '__main__':
    print('The list of products with a unit price above 1000:', unit_price_above_1000)
    print('Total category revenue:',get_revenue(sales_week1))
    print('Sorted orders by revenue', orders_by_revenue)
    print('List of unique cities:', unique_cities)




