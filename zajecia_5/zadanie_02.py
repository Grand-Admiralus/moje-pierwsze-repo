def ocena(punkty):
    if punkty in range(0,55):
        return 2
    if punkty in range(55,70):
        return 3
    if punkty in range(70,90):
        return 4
    return 5

a = {}
for i in range(3):
    st = str(input("Podaj imię studenta: "))
    w = int(input("Podaj wynik studenta: "))
    a[st] = ocena(w)

for i in a:
    print(f"{i}: {a.get(i)}")
