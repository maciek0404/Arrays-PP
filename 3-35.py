def transpose_matrix(m):
    rows = len(m)
    cols = len(m[0])
    t = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(m[r][c])
        t.append(new_row)

    return t

def print_matrix(M):
    for row in M:
        print(" ".join(str(x) for x in row))
    print()



m1 = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

m2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

m3 = [
    [5, 6, 7, 8]
]

print("Original matrix 1:")
print_matrix(m1)
print("Transposed:")
print_matrix(transpose_matrix(m1))

print("Original matrix 2:")
print_matrix(m2)
print("Transposed:")
print_matrix(transpose_matrix(m2))

print("Original matrix 3:")
print_matrix(m3)
print("Transposed:")
print_matrix(transpose_matrix(m3))