grid = '''
#######
#######
#######
#######
#######
#######
#######
'''.strip().splitlines()

# assuming grid is square
SIZE = len(grid)


if __name__ == '__main__':
    count = 0

    for y in range(SIZE):
        for x in range(SIZE):

            if grid[y][x] != '#':
                continue

            sub_size = SIZE - max(y, x)
            
            for x_off in range(1, SIZE - x ):
                for y_off in range(0, SIZE - y):

                    y1, x1 = y+y_off, x+x_off
                    y2, x2 = y+x_off, x-y_off
                    y3, x3 = y+y_off+x_off, x+x_off-y_off

                    if min(x1, x2, x3, y1, y2, y3) < 0:
                        continue

                    if max(x1, x2, x3, y1, y2, y3) >= SIZE:
                        continue

                    if grid[y1][x1] == '#' \
                    and grid[y2][x2] == '#' \
                    and grid[y3][x3] == '#':
                        count += 1

    print('\n'.join(grid))
    print("COUNT", count)