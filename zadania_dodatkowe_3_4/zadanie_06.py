n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę do wpisania: ")))

parz = []
nieparz = []

for i in a:
    if i%2 == 0:
        parz.append(i)
    else:
        nieparz.append(i)

print(f"Parzyste: {parz}")
print(f"Nieparzyste: {nieparz}")