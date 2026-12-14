def count_squares(matrix: list[list[str]]) -> int:
    num_squares = 0

    for i, row in enumerate(matrix):
        for j, char in enumerate(row):
            if char == '#':
                # check rest of line for other trees
                for k in range(j+1, min(len(row), j + len(matrix) - i)):
                    if row[k] == '#':
                        # two corner candidates, check other two
                        bottom_row_idx = i + k - j
                        if matrix[bottom_row_idx][j] == '#' and matrix[bottom_row_idx][k] == '#':
                            num_squares += 1
    return num_squares

def count_rotated_squares(matrix: list[list[str]]) -> int:
    num_squares = 0

    for i, row in enumerate(matrix):
        for j, char in enumerate(row):
            if char == '#':
                # check for another tree in rest of matrix
                for i2 in range(i + 1, len(matrix)):
                    for j2, char2 in enumerate(matrix[i2]):
                        if char2 == '#':
                            # two corner candidates, check other two
                            delta_i = i2 - i
                            delta_j = j2 - j

                            # only count squares once: top to bottom, left to right
                            if delta_j < 0 or delta_i < 0:
                                continue

                            i3 = i + delta_j
                            j3 = j - delta_i

                            if i3 >= len(matrix) or j3 >= len(row) or j3 < 0:
                                continue

                            i4 = i2 + delta_j
                            j4 = j2 - delta_i

                            if i4 >= len(matrix) or j4 >= len(row) or j4 < 0:
                                continue

                            third_corner = matrix[i3][j3]
                            fourth_corner = matrix[i4][j4]

                            if third_corner == '#' and fourth_corner == '#':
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
print(count_rotated_squares(matrix))

