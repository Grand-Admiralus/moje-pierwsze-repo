n = int(input("Podaj ilość liczb do wpisania: "))
a = 0
b = []
c = 0

while a != n:
    c = int(input("Podaj nieujemną liczbę całkowitą: "))
    if c == 0:
        pass
    else:
        b.append(c)
    a += 1

for i in b:
    print(i)