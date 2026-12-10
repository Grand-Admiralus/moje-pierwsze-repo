n = int(input("Podaj swój wynik: "))

if n >= 10:
	print("Zaliczone")
else:
	print("Niezaliczone")
	print(f"Brakuje punktów: {10-n}")