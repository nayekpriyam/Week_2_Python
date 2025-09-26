def diagonalSums(matrix):
    n = len(matrix)
    primary = sum(matrix[i][i] for i in range(n))
    secondary = sum(matrix[i][n-i-1] for i in range(n))
    return primary, secondary

mat = [[1,2,3],[4,5,6],[7,8,9]]
print(diagonalSums(mat)) 
