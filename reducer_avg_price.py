#!/usr/bin/env python3
import sys

current_airline = None
sum_price = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    airline, price = line.split("\t", 1)
    try:
        price = float(price)
    except:
        continue

    if current_airline == airline:
        sum_price += price
        count += 1
    else:
        if current_airline:
            avg = sum_price / count if count else 0
            print(f"{current_airline}\t{avg:.2f}\t{count}")
        current_airline = airline
        sum_price = price
        count = 1

if current_airline:
    avg = sum_price / count if count else 0
    print(f"{current_airline}\t{avg:.2f}\t{count}")
