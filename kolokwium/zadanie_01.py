n = int(input())

if n <= 20:
    print("Wystarczy miejsc")
else:
    print("Za mało miejsc")
    print(f"Brakuje miejsc: {n-20}")