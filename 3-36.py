def convert_2d_to_1d(tab2d):
    tab1d = []
    for wiersz in tab2d:
        for element in wiersz:
            tab1d.append(element)
    return tab1d

tab1 = [
    [2, 3],
    [1, 5]
]

tab2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

tab3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]


print("Tablica 1D z tablicy 1:", convert_2d_to_1d(tab1))
print("Tablica 1D z tablicy 2:", convert_2d_to_1d(tab2))
print("Tablica 1D z tablicy 3:", convert_2d_to_1d(tab3))
