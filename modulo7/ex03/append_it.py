#!/usr/bin/env python3
import sys

sys.argv.pop(0)
with_arr = []

if len(sys.argv) == 0:
    print("none")

for x in sys.argv:
    pos = x.find("ism")

    with_arr = len(x) >= 3 and pos >= len(x) - 3
    if not with_arr:
        print(x + "ism")
