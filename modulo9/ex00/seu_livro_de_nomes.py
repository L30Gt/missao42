#!/usr/bin/env python3

def array_de_nomes(pessoas):
    full_nomes = []
    for first, last in pessoas.items():
        full_nomes.append(first.capitalize() + " " + last.capitalize())
    print(full_nomes)

pessoas = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

array_de_nomes(pessoas)