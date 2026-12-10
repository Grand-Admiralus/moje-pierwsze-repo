n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę do wpisania: ")))

b = sum(a)/len(a)
c = []

for i in a:
    if i > b:
        c.append(i)

print(f"Średnia: {b}")
print(f"Większe od średniej: {c}")