import numpy as np

    
n = int(input("Podaj ilość pomiarów: "))
a = []

for i in range(n):
    b = float(input("Podaj liczbę w przedziale 0.1-10.0: "))
    a.append(b)

def filtruj_pomiary(pomiary):
    for i in pomiary:
        if i < 0.1 or i > 10.0:
            pomiary.remove(i)
    return pomiary

def filtruj_pomiary_numpy(pomiary):
    a = (np.ma.masked_outside(pomiary, 0.1, 10.0)).tolist()
    return a
    
c = filtruj_pomiary_numpy(a)
for i in c:
    if i is None:
        c.remove(i)

print(f"Poprawne NumPy: {c}")
print(f"Liczba pomiarów NumPy: {len(c)}")    
print(f"Poprawne: {filtruj_pomiary(a)}")
print(f"Liczba pomiarów: {len(filtruj_pomiary(a))}")