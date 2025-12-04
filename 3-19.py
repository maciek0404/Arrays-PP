numbers = [3.5, 7.2, 1.9, 4.4, 6.0, 2.3]

value = float(input("Podaj wartość: "))

count = 0
for x in numbers:
    if x > value:
        count += 1

print("Liczba elementów większych od podanej wartości:", count)