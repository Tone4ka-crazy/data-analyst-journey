import csv

def clean_sales(path, bad_rows_path="bad_rows.csv"):
    clean_rows = []
    count_bad = 0
    unique_id = set()

    with open(path, mode='r', encoding='utf-8', newline='') as infile,\
    open(bad_rows_path, mode='w', encoding='utf-8', newline='') as outfile:

        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, extrasaction='ignore')

        writer.writeheader()
        for row in reader:
            try:
                row['quantity'] = int(row['quantity'])
            except (ValueError, TypeError):
                count_bad += 1
                writer.writerow(row)
                continue

            order_id = row['order_id'].strip()
            if order_id in unique_id:
                continue
            unique_id.add(order_id)

            row['city'] = row['city'].strip().title()

            clean_rows.append(row)
    print(f"Failed rows written to {bad_rows_path}: {count_bad}")
    return clean_rows


if __name__ == '__main__':
    filepath = 'C:/Users/User/Downloads/sales.csv'
    cleaned = clean_sales(filepath)
    print(f"Clean rows count: {len(cleaned)}")
