#!/usr/bin/env python3
import sys

sys.argv.pop(0)

if len(sys.argv) != 1:
    print("none")

else:
    answer = "Hello"

    print(f"What was the parameter? {sys.argv[0]}")

    if answer == sys.argv[0]:
        print("Good Job!")
    else:
        print("Nope, sorry...")
