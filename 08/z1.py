
FILE = 'input.txt'
# FILE = 'test.txt'

START_OFFSET = 0 

def parse_input(input:str):
    lines = [ row.split(': ')[1] for row in input.splitlines()]

    return lines[0], int(lines[1]) + START_OFFSET, int(lines[2])

if __name__ == '__main__':

    with open(FILE, 'r') as f:
        input_data = f.read()

    seed, pw_start, pw_len = parse_input(input_data)

    N = 1
    curr = seed
    curr_len = len(curr)
    v_offset = 0

    while curr_len < pw_start+pw_len:
        ext = curr[N-1-v_offset:N-1-v_offset+N]

        curr += ext[::-1]
        curr_len += N

        if len(curr) > pw_len:
            # add v_offset
            diff = len(curr) - pw_len
            new_v_offset = min(v_offset + diff, N)

            if new_v_offset < pw_start:
                curr = curr[new_v_offset-v_offset:]
                v_offset = new_v_offset
                print("Reducing:", v_offset, len(curr))

        N += 1

    print('\t', curr[pw_start-1-v_offset:pw_start-1-v_offset+pw_len])