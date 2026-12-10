a = int(input("Podaj liczbę całkowitą. Wpisz ujemną żeby zakończyć: "))
b = []
parz = 0
nieparz = 0

while a >= 0:    
    if a%2 == 0:
        parz += 1
    else:
        nieparz += 1
    b.append(a)
    a = int(input("Podaj liczbę całkowitą. Wpisz ujemną żeby zakończyć: "))

print(f"Parzyste: {parz}")
print(f"Nieprzyste: {nieparz}")