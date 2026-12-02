def wczytaj_wynik():
    a = int(input("Podaj liczbę w przedziale 0-100: "))
    while a not in range(0,101):
        print("Niepoprawny wynik")
        a = int(input("Podaj liczbę w przedziale 0-100: "))
    return a

n = int(input("Podaj ilość studentów: "))
b = []

for i in range(n):
    c = wczytaj_wynik()
    b.append(c)

print(f"Wyniki: {b}")