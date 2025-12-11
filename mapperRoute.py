#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)

for row in reader:
    try:
        origin = row[2].strip()
        dest = row[3].strip()
        if origin and dest:
            route = origin + "-" + dest
            print(f"{route}\t1")
    except Exception:
        continue
