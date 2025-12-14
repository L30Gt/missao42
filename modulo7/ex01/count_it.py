#!/usr/bin/env python3
import sys
sys.argv.pop(0)
i = 0

print(f"Parameters: {len(sys.argv)}")

for x in sys.argv:
    print(f"{sys.argv[i]}: {len(sys.argv[i])}")
    i += 1
