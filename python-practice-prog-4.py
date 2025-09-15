arr = [[[0 for k in range(8)] for j in range(5)] for i in range(3)]
for i in range(len(arr)):
    for j in range(len(arr[i])):
        print(arr[i][j])
    print()