def addPolynomials(p1, p2):
    n, m = len(p1), len(p2)
    size = max(n, m)
    result = [0]*size
    for i in range(size):
        if i < n: result[i] += p1[i]
        if i < m: result[i] += p2[i]
    return result

print(addPolynomials([5,0,1], [3,2]))  