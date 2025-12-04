tab = [
    [-38, 19],
    [5, 40],
    [-7, 11],
    [29, 16]
]

# Inicjalizacja wartości skrajnych
min_val = tab[0][0]
max_val = tab[0][0]

min_pos = (0, 0)
max_pos = (0, 0)

# Przeszukiwanie tablicy
for i in range(len(tab)):           # wiersze
    for j in range(len(tab[i])):    # kolumny
        if tab[i][j] < min_val:
            min_val = tab[i][j]
            min_pos = (i, j)
        if tab[i][j] > max_val:
            max_val = tab[i][j]
            max_pos = (i, j)

print("Najmniejsza wartość:", min_val, "pozycja:", min_pos)
print("Największa wartość:",  max_val, "pozycja:", max_pos)