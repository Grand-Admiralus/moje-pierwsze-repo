n = int(input())
suma = 0

for i in range(1, n+1):
    if i%4 == 0:
        suma += i

print(suma)