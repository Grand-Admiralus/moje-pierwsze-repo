n = int(input("Podaj ilość liczb do wpisania: "))
a = 0
b = []
c = 0

while a != n:
    c = int(input("Podaj liczbę całkowitą: "))
    if c == 0:
        pass
    else:
        b.append(c)
    a += 1

c = int(input("Wpisz szukaną liczbę: "))

a = 0
d = []
for i in b:
    if i == c:
        d.append(a)
        a += 1
    else:
        a += 1

if len(d) != 0:
    for i in d:
        print(f"Indeks: {i}")
else:
    print("Nie znaleziono!")