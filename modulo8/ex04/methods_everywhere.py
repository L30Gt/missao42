#!/usr/bin/env python3
import sys

sys.argv.pop(0)

def shrink(msg):
    print(msg[:8])

def enlarge(msg):
    while len(msg) < 8:
        msg += "Z"
    print(msg)

if len(sys.argv) == 0:
    print("none")
    exit()

msg = sys.argv

for x in msg:
    if len(x) > 8:
        shrink(x)
    elif len(x) < 8:
        enlarge(x)
    else:
        print(x)