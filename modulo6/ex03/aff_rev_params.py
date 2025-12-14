#!/usr/bin/env python3
import sys
sys.argv.pop(0)

if len(sys.argv) <= 2:
    print("none")
else:
    sys.argv.reverse()
    for x in sys.argv:
        print(x)
