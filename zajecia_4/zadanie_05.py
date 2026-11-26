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

c = []
c.append(b[0])
for i in b:
    if i > c[0]:
        c.remove(c[0])
        c.append(i)

print(f"Największa: {c[0]}")
    