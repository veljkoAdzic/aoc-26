grid = '''
#####
#####
#####
#####
#####
'''.strip().splitlines()

# assuming grid is square
SIZE = len(grid)


if __name__ == '__main__':
    count = 0

    for row in range(SIZE):
        for col in range(SIZE):

            if grid[row][col] != '#':
                continue

            for off in range(1, SIZE - max(row, col)):
                rd = row+off
                cd = col+off

                if grid[row][cd] == '#' \
                   and grid[rd][col] == '#' \
                   and grid[rd][cd] == '#':
                    count += 1

    print("COUNT", count)