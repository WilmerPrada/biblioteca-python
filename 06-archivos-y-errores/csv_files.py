"""
Working with CSV files in Python (standard library ``csv`` module).

CSV (comma-separated values) is the simplest way to exchange tabular data:
exports from spreadsheets, reports, imports into a database, and so on.
Python ships with the ``csv`` module, so no installation is needed.

Syntax at a glance
------------------
    import csv

    # Writing rows from lists
    with open("data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "price"])      # one row
        writer.writerows([["apple", 1.2]])      # many rows

    # Writing rows from dictionaries (recommended: self-documenting)
    with open("data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "price"])
        writer.writeheader()
        writer.writerow({"name": "apple", "price": 1.2})

    # Reading rows as dictionaries
    with open("data.csv", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            print(row["name"], row["price"])    # values are always str

Key ideas
---------
- Always open CSV files with ``newline=""`` so the module can handle the
  line endings itself (this matters on Windows).
- Every value read from a CSV is a string: convert with ``int()`` /
  ``float()`` before doing arithmetic.
- Fields that contain the delimiter, quotes or new lines are quoted
  automatically when writing and unquoted when reading.
- European spreadsheets often use ``;`` as the delimiter because the comma
  is the decimal separator: pass ``delimiter=";"`` when needed.
- For Excel files (.xlsx) use a third-party library such as ``openpyxl``
  (``pip install openpyxl``); CSV needs nothing extra.

Common mistakes
---------------
- Forgetting ``newline=""`` -> blank lines between rows on Windows.
- Adding numbers straight from the file -> they are strings, so ``"2" + "3"``
  gives ``"23"`` instead of ``5``.
- Splitting lines manually with ``line.split(",")`` -> breaks as soon as a
  field contains a comma inside quotes; use the ``csv`` module instead.
- Assuming the header order never changes -> ``DictReader`` protects you.

Run this file directly to see every example in action:

    python csv_files.py

© 2026 Wilmer Prada. All rights reserved.
"""

import csv
import io
from collections import defaultdict


# ---------------------------------------------------------------------------
# Example 1: write rows from dictionaries, then read them back
# ---------------------------------------------------------------------------

def write_products() -> str:
    """Return CSV text built with DictWriter (in memory, no file needed)."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["name", "category", "price"])
    writer.writeheader()
    writer.writerows(
        [
            {"name": "apple", "category": "fruit", "price": 1.20},
            {"name": "bread, whole grain", "category": "bakery", "price": 2.50},
            {"name": "milk", "category": "dairy", "price": 0.95},
        ]
    )
    return buffer.getvalue()


# Expected output (note the quotes around the field that contains a comma):
# name,category,price
# apple,fruit,1.2
# "bread, whole grain",bakery,2.5
# milk,dairy,0.95


def read_products(csv_text: str) -> list[dict]:
    """Read CSV text with DictReader and convert the price to float."""
    products = []
    for row in csv.DictReader(io.StringIO(csv_text)):
        row["price"] = float(row["price"])  # CSV values arrive as strings
        products.append(row)
    return products


# ---------------------------------------------------------------------------
# Example 2: a small report grouped by category
# ---------------------------------------------------------------------------

def totals_by_category(products: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for product in products:
        totals[product["category"]] += product["price"]
    return dict(totals)


# Expected output:
# {'fruit': 1.2, 'bakery': 2.5, 'dairy': 0.95}


# ---------------------------------------------------------------------------
# Example 3: European format (semicolon delimiter, comma decimals)
# ---------------------------------------------------------------------------

EUROPEAN_CSV = "name;price\napple;1,20\nmilk;0,95\n"


def read_european_prices(csv_text: str) -> list[tuple[str, float]]:
    rows = []
    for row in csv.DictReader(io.StringIO(csv_text), delimiter=";"):
        price = float(row["price"].replace(",", "."))
        rows.append((row["name"], price))
    return rows


# Expected output:
# [('apple', 1.2), ('milk', 0.95)]


# ---------------------------------------------------------------------------
# Example 4: writing to and reading from a real file
# ---------------------------------------------------------------------------

def save_and_load(path: str = "products.csv") -> list[dict]:
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "price"])
        writer.writerow(["apple", 1.20])
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# Expected output:
# [{'name': 'apple', 'price': '1.2'}]   <- price is still a string here


if __name__ == "__main__":
    text = write_products()
    print("--- CSV written with DictWriter ---")
    print(text, end="")

    products = read_products(text)
    print("\n--- Products read back (price converted to float) ---")
    for product in products:
        print(product)

    print("\n--- Totals by category ---")
    print(totals_by_category(products))

    print("\n--- European format (delimiter=';') ---")
    print(read_european_prices(EUROPEAN_CSV))

    print("\n--- Real file round-trip (products.csv) ---")
    print(save_and_load())
