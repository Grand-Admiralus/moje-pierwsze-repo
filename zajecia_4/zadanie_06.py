n = int(input("Podaj ilość studentów: "))
a = 0
b = []
c = 0


while a != n:
    c = int(input("Podaj wynik studenta w przedziale od 0-100: "))
    if c not in range (0,101):
        print("Niepoprawny wynik.")
    else:
        b.append(c)
        a += 1

c = 0
for i in b:
    c += i

print(f"Wyniki: {b}")
print(f"Średnia: {c/n}")

c = 0
for i in b:
    if i >= 50:
        c += 1

print(f"Liczba zaliczeń: {c}")