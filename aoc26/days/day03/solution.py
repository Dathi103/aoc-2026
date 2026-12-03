def part1(data: str):
    grid = data.split()
    size = len(grid)
    n_squares = 0
    for i, line in enumerate(grid):
        for j, point in enumerate(line):
            if point != "#":
                continue
            for n in range(1, min(size - j, size - i)):
                if (
                    grid[i][j + n] == "#"
                    and grid[i + n][j] == "#"
                    and grid[i + n][j + n] == "#"
                ):
                    n_squares += 1
    return n_squares


def part2(data: str):
    grid = data.split()
    size = len(grid)
    n_squares = 0
    for a_i, line in enumerate(grid):
        for a_j, a in enumerate(line):
            if a != "#":
                continue
            for b_i in range(a_i, size):
                for b_j in range(a_j + 1, size):
                    if grid[b_i][b_j] == "#":
                        row_d = b_i - a_i
                        col_d = b_j - a_j
                        if (
                            0 <= a_i + (col_d + row_d) < size
                            and 0 <= a_j + (col_d - row_d) < size
                            and 0 <= a_i + col_d < size
                            and 0 <= a_j - row_d < size
                            and grid[a_i + (col_d + row_d)][a_j + (col_d - row_d)]
                            == "#"
                            and grid[a_i + col_d][a_j - row_d] == "#"
                        ):
                            n_squares += 1
    return n_squares
