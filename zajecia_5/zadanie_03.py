def przywitaj(imie):
    return print(f"Cześć, {imie}!")

a = []
for i in range(2):
    imie = str(input("Podaj imię: "))
    a.append(imie)

for j in range(i+1):
    przywitaj(a[j])