"""Starter structure for building a receipt from the two CSV files."""

import csv
from pathlib import Path


folder = Path(__file__).parent
products_file = folder / "products.csv"
request_file = folder / "request.csv"

def read_dictionary(filename, key_column_index):
    products = {}

    with open(filename, "r", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)  # Skip the header row

        for row in reader:
            key = row[key_column_index]
            products[key] = row

    return products

def main():
    products_dict = read_dictionary(products_file, 0)
    print(products_dict)

if __name__ == "__main__":
    main()
    