tab = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11,12,13,14,15]
]

print("Tablica przed zmianą:")
for wiersz in tab:
    print(wiersz)

tab[0], tab[2] = tab[2], tab[0]

print("Tablica po zmianie:")
for wiersz in tab:
    print(wiersz)