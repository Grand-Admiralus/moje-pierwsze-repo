n = int(input("Podaj liczbę całkowitą: "))
suma = 0

for i in range(1,n+1):
	if i%3==0:
		suma+=i

print(suma)