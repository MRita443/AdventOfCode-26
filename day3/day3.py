def count_squares(matrix:list[list[str]]) -> int:
    num_squares = 0

    for j, row in enumerate(matrix):
        for i, char in enumerate(row):
            if char == '#':
                # check rest of line for other trees
                for k in range(i+1, min(len(row), i + len(matrix) - j)):
                    if row[k] == '#':
                        # two corner candidates, check other two
                        bottom_row_idx = j + k - i
                        if matrix[bottom_row_idx][i] == '#' and matrix[bottom_row_idx][k] == '#':
                            num_squares += 1
    return num_squares

with open('day3/input.txt') as f:
    matrix = [[]]
    curr_line = 0
    for line in f:
        for char in line:
            if char != '\n':
                matrix[curr_line].append(char)
            else:
                matrix.append([])
                curr_line += 1

print(count_squares(matrix))

