#!/usr/bin/env python3

import re
import sys

sys.argv.pop(0)

if len(sys.argv) != 2:
    print("none")

else:
    entrada = sys.argv[0]
    comp_string = sys.argv[1]
    count = 0
    text = re.findall(entrada, comp_string)
    for x in text:
       count += 1

    if count == 0:
        print("none")
    else:
        print (count)
