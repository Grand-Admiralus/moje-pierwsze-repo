n = int(input())
a = []

for i in range(n):
    a.append(int(input()))

index = 0
b = 0
najw = a[0]
for i in a:
    if i > najw or i == najw:
        najw = i
        index = b
        b += 1
    else:
        b += 1

print(f"Największa: {najw}")
print(f"Indeks: {index}")