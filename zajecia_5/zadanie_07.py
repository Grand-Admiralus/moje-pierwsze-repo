def dodatnie(liczby):
    a = []
    for i in liczby:
        if i > 0:
            a.append(i)
    return a

n = int(input("Podaj ilość liczb do wpisania: "))
b = []

for i in range(n):
    c = int(input("Podaj liczbę całkowitą: "))
    b.append(c)

print(f"Oryginalna: {b}")
print(f"Dodatnie: {dodatnie(b)}")