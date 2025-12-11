    #!/usr/bin/env python3
import sys
import csv

# STDIN'den CSV okur, header'ı atlar
reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        airline = row[1].strip()
        price = row[7].strip()
        if airline and price:
            price_val = float(price)
            print(f"{airline}\t{price_val}")
    except Exception:
        # hatalı satırları at
        continue
