#!/usr/bin/env python3
import sys

sys.argv.pop(0)

if len(sys.argv) == 0:
    print("none")
    exit()

def downcase_it(msg):
    for msg in sys.argv:
        print(msg.lower())

msg = sys.argv[0]

downcase_it(msg)