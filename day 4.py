import csv

filepath = 'C:/Users/User/Downloads/sales.csv'

selected_columns = ['quantity']

with open(filepath, mode='r', encoding='utf-8', newline='') as infile,\
    open("bad_rows.csv", mode='w', encoding='utf-8', newline='') as outfile:

    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, extrasaction='ignore')

    writer.writeheader()
    count_bad = 0
    for row in reader:
        try:
            row['quantity'] = int(row['quantity'])
        except (ValueError, TypeError):
            count_bad += 1
            writer.writerow(row)

print(f"Total bad rows: {count_bad}")

