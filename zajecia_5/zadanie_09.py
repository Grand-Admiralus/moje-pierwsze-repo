def wczytaj_wynik():
    a = int(input("Podaj liczbę w przedziale 0-100: "))
    while a not in range(0,101):
        print("Niepoprawny wynik")
        a = int(input("Podaj liczbę w przedziale 0-100: "))
    return a

def suma_liczb(liczby):
    suma = 0
    for i in liczby:
        suma += i
    return suma

def srednia(wyniki):
    return suma_liczb(wyniki)/len(wyniki)

def liczba_zaliczen(wyniki):
    a = 0
    for i in wyniki:
        if i >= 50:
            a += 1
    return a
            

n = int(input("Podaj ilość studentów: "))
b = []

for i in range(n):
    c = wczytaj_wynik()
    b.append(c)

print(f"Wyniki: {b}")
print(f"Średnia: {srednia(b)}")
print(f"Liczba zaliczeń: {liczba_zaliczen(b)}")