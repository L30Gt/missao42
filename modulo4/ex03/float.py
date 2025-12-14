#!/usr/bin/env python3
sc = input("Me dê um número: ")
num = float(sc)

if num%1 == 0:
    print("Este número é um inteiro.")
else:
    print("Este número é um decimal.")