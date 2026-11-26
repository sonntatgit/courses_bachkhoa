def matrix_multiplication(a, b):
    res = []
    row_len_a = len(a)
    col_len_a = len(a[0])
    col_len_b = len(b[0])

    for idx_row_a in range(row_len_a):
        row_res = [] 
        for idx_col_b in range(col_len_b):    
            row_idx_sum = 0
            for idx_col_a in range(col_len_a):
                row_idx_sum += a[idx_row_a][idx_col_a] * b[idx_col_a][idx_col_b]

            row_res.append(row_idx_sum)
        res.append(row_res)

    return res

a = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
b = [[1, 1], [1, 1]]
