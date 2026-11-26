def matrix_convolution(a, b):
    #for easy calculation, we will use a nxn matrix instead of an abitrary matrix
    conv_window = b
    entry_matrix = a
    conv_size = len(conv_window)

    iterations = len(entry_matrix) - conv_size + 1

    matrix_res = []

    for i in range(iterations):
        row_res = []
        for j in range(iterations):
            conv_matrix = [row[j: j + conv_size] for row in entry_matrix[i: i + conv_size]]
            row_idx_sum = 0

            for row in range(conv_size):
                for col in range(conv_size):
                    row_idx_sum += conv_matrix[row][col] * conv_window[row][col]
            row_res.append(row_idx_sum)

        
        matrix_res.append(row_res)

    return matrix_res
