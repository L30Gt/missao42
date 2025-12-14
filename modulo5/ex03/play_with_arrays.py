#!/usr/bin/env python3
nums = [2, 8, 9, 48, 8, 22, -12, 2]
i = 0
filtrado = []
print(f"Original: {nums}")

for x in nums:
    nums[i] += 2
    i += 1

for x in nums:
    if x > 5:
        filtrado.append(x)
        x = set(filtrado)
    
print(set(filtrado))
