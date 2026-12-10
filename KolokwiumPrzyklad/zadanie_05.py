n = int(input("Podaj ilość studentów: "))
wyniki = []

for i in range(n):
    wynik = int(input("Podaj wynik studenta: "))
    while wynik not in range(0,101):
        print("Niepoprawny wynik")
        wynik = int(input("Podaj wynik studenta: "))
    wyniki.append(wynik)

p = int(input("Podaj próg zaliczeniowy: "))

suma = 0
zdane = 0

for i in wyniki:
    if i > p:
        suma += i
        zdane += 1

print(f"Wyniki: {wyniki}")
print(f"Powyżej progu: {zdane}")
print(f"Suma powyżej progu: {suma}")