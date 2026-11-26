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

d = []
for i in b:
    if i > 0:
        d.append(i)

print(f"Dodatnie: {d}")
print(f"Liczba dodatnich: {len(d)}")