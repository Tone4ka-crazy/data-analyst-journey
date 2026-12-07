# Given prices = [1450, 980, 420, 6200, 650, 480], find the total, the average, the max and the min. First use loops only, then use sum, max and min.
# Count how many prices are above the average.
# Print FizzBuzz for 1–30.

prices = [1450, 980, 420, 6200, 650, 480]

def total(prices):
    total_sum = 0
    for price in prices:
        total_sum += price
    return total_sum

def average(prices):
    num_prices = len(prices)
    if num_prices == 0:
        return None
    return total(prices) / num_prices

def maximum(prices):
    if not prices:
        return None
    max_price = prices[0]
    for price in prices:
        if price > max_price:
            max_price = price
    return max_price

def minimum(prices):
    if not prices:
        return None
    min_price = prices[0]
    for price in prices:
        if price < min_price:
            min_price = price
    return min_price

def above_average(prices):
    if not prices:
        return None
    average_price = average(prices)
    count = 0
    for price in prices:
        if price > average_price:
            count += 1
    return count

built_in_total = sum(prices)
built_in_avg = sum(prices) / len(prices)
built_in_max = max(prices)
built_in_min = min(prices)

def fizzbuzz(limit=30):
    for num in range(1, limit+1):
        if num % 3 == 0 and num % 5 == 0:
            print("FizzBuzz")
        elif num % 3 == 0:
            print("Fizz")
        elif num % 5 == 0:
            print("Buzz")
        else:
            print(num)

if __name__ == '__main__':
    print(f'Total = {total(prices)}, built in total = {built_in_total}')
    print(f'Average = {average(prices)}, built in average = {built_in_avg}')
    print(f'Maximum = {maximum(prices)}, built in max = {built_in_max}')
    print(f'Minimum = {minimum(prices)}, built in min = {built_in_min}')
    print(f'Prices that above average price: {above_average(price)}')
    fizzbuzz()
