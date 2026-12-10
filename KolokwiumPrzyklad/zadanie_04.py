n = int(input("Podaj ilośc liczb całkowitych: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę całkowitą: ")))

najw = a[0]
indeks = 0
b = 0

for i in a:
    if i > najw:
        najw = i
        indeks = b
        b+=1
    else:
        b+=1

print(f"Największa: {najw}")
print(f"Indeks: {indeks}")