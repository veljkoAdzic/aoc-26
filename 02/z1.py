

SEQUENCE = 'roygbv'
SEQUENCE_LEN = len(SEQUENCE)
MAPPINGS = { ch: i for i, ch in enumerate(SEQUENCE) }

FILE = 'input-1.txt'
# FILE = 'input-test.txt'

# program = 'vvvvvv'

if __name__ == '__main__':
    with open(FILE, 'r') as f:
        program = f.read()

    last = MAPPINGS['r']
    dist = 0

    for ch in program:
        curr = MAPPINGS[ch]

        if last >= curr:
            dist += SEQUENCE_LEN - last + curr
        else:
            dist += curr - last

        last = curr

    print(dist)