# Funkcja tworząca macierz jednostkową n x n
def identity_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)
    return matrix


# Funkcja drukująca macierz 2D
def print_matrix(tab):
    for row in tab:
        for element in row:
            print(element, end=" ")
        print()
    print()  




print("Macierz jednostkowa 3x3:")
print_matrix(identity_matrix(3))

print("Macierz jednostkowa 5x5:")
print_matrix(identity_matrix(5))

print("Macierz jednostkowa 8x8:")
print_matrix(identity_matrix(8))