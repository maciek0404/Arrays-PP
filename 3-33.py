
tab = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]

print("Tablica przed zmianą:")
for wiersz in tab:
    print(wiersz)

for i in range(3):  
    tab[i][0], tab[i][4] = tab[i][4], tab[i][0]

print("\nTablica po zmianie:")
for wiersz in tab:
    print(wiersz)