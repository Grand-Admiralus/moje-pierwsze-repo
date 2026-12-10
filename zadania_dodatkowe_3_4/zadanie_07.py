n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę do wpisania: ")))

b = [a[0]]
for i in a:
    if i < b[0]:
        b.remove[0]
        b.append(i)
    else:
        pass

c = 0
for i in a:
    if i == b[0]:
        c += 1

print(f"Najmniejsza: {b[0]}")
print(f"Liczba wystąpień: {c}")