#!/usr/bin/env python3
sc = input("Insira um número menor que 25: ")
num = int(sc)

if num > 25:
    print("ERROR")

while num <= 25:
    print("Dentro do loop, minha variável é: " + str(num))
    num += 1
