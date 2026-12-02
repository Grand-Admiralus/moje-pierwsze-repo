def czy_parzysta(liczba):
    if liczba%2 == 0:
        return "Parzysta"
    return "Nieparzysta"

a = int(input("Podaj swoją liczbę: "))
print(czy_parzysta(a))
