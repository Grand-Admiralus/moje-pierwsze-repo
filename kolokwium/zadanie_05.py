n = int(input())
wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik not in range(0,101):
        print("Niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)

p = int(input())
while p not in range(0, 101):
    print("Niepoprawny próg")
    p = int(input())

zdane = 0
suma = 0
for i in wyniki:
    if i >= p:
        zdane += 1
        suma += i

print(f"Wyniki: {wyniki}")
print(f"Co najmniej próg: {zdane}")
print(f"Suma wyników: {suma}")