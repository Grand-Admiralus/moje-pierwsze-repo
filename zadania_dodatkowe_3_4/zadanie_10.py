n = int(input("Podaj ilość liczb do wpisania: "))
a = []

for i in range(n):
    a.append(int(input("Podaj liczbę całkowitą: ")))

b = int(input("Podaj liczbę do znalezienia: "))
while b not in a:
    b = int(input("Nie znaleziono, podaj inną liczbę: "))

c = 0    
for i in a:
    if i == b:
        c+=1

print(f"Liczba wystąpień: {c}")