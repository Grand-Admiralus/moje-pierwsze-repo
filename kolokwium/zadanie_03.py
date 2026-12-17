a = 0
suma = 0
n = 0

while a != -2:
    a = int(input())
    suma += a
    n += 1
suma += 2
n += -1

print(f"Suma: {suma}")
print(f"Liczba wartości: {n}")