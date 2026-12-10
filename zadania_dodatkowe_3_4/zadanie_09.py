n = int(input("Podaj ilość liczb do wpisania: "))
a = []
b = 0
c = []

for i in range(n):
    c.append(b)
    b = int(input("Podaj liczę parzystą z przedziału 0-20 do wpisania: "))
    while not b%2 == 0 or b not in range(0,21):
        print("Niepoprawna liczba")
        b = int(input("Podaj liczę parzystą z przedziału 0-20 do wpisania: "))

c.append(b)
c.remove(c[0])

print(f"Liczby: {c}")
print(f"Suma: {sum(c)}")