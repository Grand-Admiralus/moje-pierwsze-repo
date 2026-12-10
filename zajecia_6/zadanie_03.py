import numpy as np

def wektor_do_celu(pozycja, cel):
    return cel - pozycja

def odleglosc_numpy(pozycja, cel):
    return np.linalg.norm((cel - pozycja).tolist())

x = float(input())
y = float(input())
cel_x = float(input())
cel_y = float(input())

pozycja = np.array([x, y], dtype = float)
cel = np.array([cel_x, cel_y], dtype=float)

print(f"Wektor: {wektor_do_celu(pozycja, cel).tolist()}")
print(f"NumPy: {odleglosc_numpy(pozycja, cel):.3f}")