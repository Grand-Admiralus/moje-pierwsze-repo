def suma_liczb(liczby):
    suma = 0
    for i in liczby:
        suma += i
    return suma

n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    b = int(input("Podaj liczbę całkowitą: "))
    if b == 0:
        pass
    else:
        a.append(b)

print(suma_liczb(a))