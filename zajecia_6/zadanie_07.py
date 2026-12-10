import math
import numpy as np

def czy_przeszkodza(poprawne_pomiary, prog):
    for i in poprawne_pomiary:
        if i < prog:
            return True
    return False

x = float(input("x: "))
y = float(input("y: "))
cel_x = float(input("cel x: "))
cel_y = float(input("cel y: "))
pozycja = np.array([x, y])
cel = np.array([cel_x, cel_y])
wektor = cel - pozycja
odległość = math.sqrt((x-cel_x)**2 + (y-cel_y)**2)

n = int(input("n pomiarów: "))
while n < 0:
    print("ERROR. Podaj poprawną liczbę.")
    n = int(input("n pomiarów: "))

pomiary = []
for i in range(n):
    pomiary.append(float(input("Pomiar: ")))
for i in pomiary:
    if i<0 or i>10:
        pomiary.remove(i)

prog = float(input("Próg: "))

print(f"Wektor: {wektor.tolist()}")
print(f"Odległość: {odległość}")
print(f"Poprawne pomiary: {pomiary}")
if czy_przeszkodza(pomiary, prog) == True:
    print("Decyzja: STOP")
else:
     print("Decyzja: DROGA WOLNA")