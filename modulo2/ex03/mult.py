#!/usr/bin/env python3
sc = input("Insira o primeiro número: ")
n1 = int(sc)

sc = input("Insira o segundo número: ")
n2 = int(sc)

mult = n1 * n2

print(str(n1) + " x " + str(n2) + " = " + str(mult))

if mult > 0:
    print("O resultado é positivo")
elif mult < 0:
    print("O resultado é negativo")
else:
    print("O resultado é positivo e negativo")
