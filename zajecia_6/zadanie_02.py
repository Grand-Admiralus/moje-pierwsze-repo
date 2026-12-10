import math
import numpy as np

def odleglosc_math(pozycja, cel):
    return math.sqrt((x-cel_x)**2 + (y-cel_y)**2)

def odleglosc_numpy(pozycja, cel):
    return np.linalg.norm((cel - pozycja).tolist())

x = float(input())
y = float(input())
cel_x = float(input())
cel_y = float(input())

pozycja = np.array([x, y], dtype = float)
cel = np.array([cel_x, cel_y], dtype=float)

print(f"math: {odleglosc_math(pozycja, cel):.3f}")
print(f"NumPy: {odleglosc_numpy(pozycja, cel):.3f}")
