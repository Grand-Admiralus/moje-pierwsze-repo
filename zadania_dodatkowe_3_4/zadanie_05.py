n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę do wpisania: ")))

for i in a[::-1]:
    print(i)