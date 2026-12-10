import numpy as np

def przesun(pozycja, przesuniecie):
    return pozycja+przesuniecie

x = float(input())
y = float(input())
dx = float(input())
dy = float(input())

pozycja = np.array([x, y])
przesuniecie = np.array([dx, dy])

print(f"Pozycja: {(przesun(pozycja, przesuniecie)).tolist()}")