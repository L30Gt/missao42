#!/usr/bin/env python3
import sys

sys.argv.pop(0)

if len(sys.argv) != 2:
    print("none")
else: 
    n1 = int(sys.argv[0])
    n2 = int(sys.argv[1])
    nums = []

    if n1 > n2:
        print("O primeiro num deve ser menor que o segundo")

    else:
        for x in range(n1, n2+1):
            nums.append(x)
        print(nums)
