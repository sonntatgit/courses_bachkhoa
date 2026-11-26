matrix = []
res_count = 0

for _ in range(9):
    row = list(map(int, input().split()))
    matrix.append(row)


def satisfy_condition(val, r, c):
    for i in range(9):
        if (matrix[i][c] == val) or (matrix[r][i] == val):
            return False
    
    row_index = (r // 3) * 3
    col_index = (c // 3) * 3

    for j in range(3):
        for k in range(3):
            if matrix[j + row_index][k + col_index] == val:
                return False
    
    return True


def Try():
    global res_count
    
 
    for row in range(9):
        for col in range(9):
            if (matrix[row][col] == 0):

                for val in range(1, 10):
                    if satisfy_condition(val, row, col):
                        matrix[row][col] = val
                        Try()
                        matrix[row][col] = 0
                
                return
            
    res_count += 1
                            

Try()
print(res_count)
