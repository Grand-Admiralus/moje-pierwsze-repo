import numpy as np

def indeks_najblizszego(pomiary):
    indeks = None
    for i in range(len(pomiary)):
        if pomiary[i] > 0:
            if indeks is None or pomiary[i] < pomiary[indeks]:
                indeks = i
    return indeks

n = int(input("Podaj ilość pomiarów: "))
a = []

for i in range(n):
    b = float(input("Podaj pomiar: "))
    a.append(b)

print(f"Czujnik: {indeks_najblizszego(a)}")
print(f"Odległość: {a[int(indeks_najblizszego(a))]:.3f}")