from math import sqrt, ceil

FILE = 'input.txt'
# FILE = 'test.txt'

START_OFFSET = 100_000_000_000_000 

def parse_input(input:str):
    lines = [ row.split(': ')[1] for row in input.splitlines()]

    return lines[0], int(lines[1]) + START_OFFSET, int(lines[2])

def get_n(i:int):
    return ceil( ( sqrt( 1 + 8*i ) - 1 ) / 2 )

def get_char(seed:str, target:int):
    if target < len(seed):
        return seed[target]

    N = get_n(target - len(seed) + 0.01)

    lower_bound = ( N*N - N ) // 2 + len(seed)

    delta = target - lower_bound

    lower_bound = N-1 
    upper_bound = lower_bound + N-1
    new_target = upper_bound - delta

    return get_char(seed, new_target)


if __name__ == '__main__':

    with open(FILE, 'r') as f:
        input_data = f.read()


    seed, pw_start, pw_len = parse_input(input_data)

    res = ""

    for i in range(pw_len):
        target = pw_start-1 + i

        res += get_char(seed, target)

    print(res)
