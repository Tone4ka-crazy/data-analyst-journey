import string

def to_usd(uah, rate=41.5):
    try:
        uah = float(uah)
        return round(uah / rate, 2)
    except ValueError:
        return 'Please enter a numeric value'


def is_prime(n):
    try:
        n = int(n)
    except (ValueError, TypeError):
        return False
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def word_count(text):
    wordlist = {}
    for word in text.lower().split():
        raw_word = word.strip(string.punctuation)
        if raw_word in wordlist:
            wordlist[raw_word] += 1
        else:
            wordlist[raw_word] = 1
    return wordlist

def describe(numbers):
    if not numbers:
        return {}
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2 if n % 2 == 0 else sorted_nums[mid]
    return {
        'count': n,
        'mean': sum(numbers) / n,
        'median': median,
        'min': min(numbers),
        'max': max(numbers),
    }

if __name__ == '__main__':
    uah = input('Input the uah: ')
    print(f'Conversion {uah} uah is {to_usd(uah)} usd')

    primes_below_100 = [i for i in range(2, 100) if is_prime(i)]
    print('Primes below 100:', primes_below_100)

    text = input('Input the text: ')
    print('The summary of text:', word_count(text))

    raw_numbers = input('Input the numbers separated by space: ')
    num_list = [float(x) for x in raw_numbers.split()]
    print('The statistics of numbers:', describe(num_list))
