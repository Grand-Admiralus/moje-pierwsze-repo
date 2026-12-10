import numpy as np
import sys

def czy_przeszkodza(poprawne_pomiary, prog):
    for i in poprawne_pomiary:
        if i < prog:
            return True
    return False

n = int(input("Podaj ilość pomiarów: "))
pomiary = []
a = None
if n == 0:
    print("BRAK DANYCH")
    sys.exit()
    
else:
    for i in range(n):
        a = float(input("Podaj pomiar: "))
        pomiary.append(a)

pomiary = np.array(pomiary)
prog = float(input("Podaj próg przeszkody: "))

if czy_przeszkodza(pomiary, prog) == True:
    print("STOP")
else:
     print("DROGA WOLNA")