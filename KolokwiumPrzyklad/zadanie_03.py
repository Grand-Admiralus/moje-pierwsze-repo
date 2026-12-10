a = []

n = int(input("Podaj liczbę. Jeśli chcesz skończyć wpisz 0: "))
while n != 0:
	a.append(n)
	n = int(input("Podaj liczbę. Jeśli chcesz skończyć wpisz 0: "))
		
suma = 0
for i in a:
	suma += i

print(f"Suma: {suma}")
print(f"Liczba wartości: {len(a)}")