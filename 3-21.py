arr1 = [3, 7, 5]
arr2 = [1, 3, 5, 7, 9, 11]

is_subset = True

for x in arr1:
    found = False
    for y in arr2:
        if x == y:
            found = True
            break
    if not found:
        is_subset = False
        break

if is_subset:
    print("Pierwsza tablica jest podzbiorem drugiej.")
else:
    print("Pierwsza tablica NIE jest podzbiorem drugiej.")