#!/usr/bin/env python3
import sys
import re

sys.argv.pop(0)

if len(sys.argv) != 1:
    print("none")

else:
    for x in sys.argv[0]:
        count = re.findall('z', sys.argv[0])
    if not count:
        print("none")
    else:
        print("".join(count))
