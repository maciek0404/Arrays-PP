arr = [[0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0],
       [0,0,0,0,0]
       ] 

for i in range(5):          
    for j in range(5):      
        arr[i][j] = (i + 1) * (j + 1)

for wiersz in arr:
    for x in wiersz:
        print(f"{x:2}", end=" ")
    print()