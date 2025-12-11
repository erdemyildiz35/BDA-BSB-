#!/usr/bin/env python3
import sys

current_route = None
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    route, one = line.split("\t",1)
    try:
        one = int(one)
    except:
        continue

    if current_route == route:
        count += one
    else:
        if current_route:
            print(f"{current_route}\t{count}")
        current_route = route
        count = one

if current_route:
    print(f"{current_route}\t{count}")
