SEQUENCE = 'rvbgyo'
SEQUENCE_LEN = len(SEQUENCE)

FILE = 'input-1.txt'

if __name__ == '__main__':
    with open(FILE, 'r') as f:
        program = f.read()

    # TET VVV
    # program = 'roygbvroygbvroygbv'

    stats = {}

    for ch in program:
        val = stats.get(ch, 0)
        stats[ch] = val + 1

    res = 0
    dist = SEQUENCE_LEN
    
    for c in SEQUENCE:

        count = stats.get(c, 0)
        
        if count == 0:
            dist -= 1
            continue
        
        res += dist + (count-1) * SEQUENCE_LEN

        dist = SEQUENCE_LEN-1

    print(res)

