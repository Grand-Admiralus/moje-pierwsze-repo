st1 = str(input("Podaj imię pierwszego studenta: "))
w1 = int(input("Podaj wynik pierwszego studenta: "))

st2 = str(input("Podaj imię drugiego studenta: "))
w2 = int(input("Podaj wynik drugiego studenta: "))

st3 = str(input("Podaj imię trzeciego studenta: "))
w3 = int(input("Podaj wynik trzeciego studenta: "))

if w1 in range(0,55):
    print(f"{st1}: 2")
elif w1 in range(55,70):
    print(f"{st1}: 3")
elif w1 in range(70,90):
    print(f"{st1}: 4")
else:
    print(f"{st1}: 5")

if w2 in range(0,55):
    print(f"{st2}: 2")
elif w2 in range(55,70):
    print(f"{st2}: 3")
elif w2 in range(70,90):
    print(f"{st2}: 4")
else:
    print(f"{st2}: 5")

if w3 in range(0,55):
    print(f"{st3}: 2")
elif w3 in range(55,70):
    print(f"{st3}: 3")
elif w3 in range(70,90):
    print(f"{st3}: 4")
else:
    print(f"{st3}: 5")