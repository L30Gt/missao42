#!/usr/bin/env python3
nums = [2,8,9,48,8,22,-12,2]
i = 0
print(f"Array Original: {nums}")

for x in nums:
    nums[i] += 2
    i += 1

print(f"Novo Array: {nums}")
