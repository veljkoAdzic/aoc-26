FILE = 'input.txt'
# FILE = 'test.txt'

if __name__ == '__main__':
    with open(FILE, 'r') as f:
        barcodes = f.read().splitlines()
        barcode = ''.join(barcodes)

    for program_len in range(1, len(barcode)+1):

        buckets = [ set(barcode[i::program_len]).difference({'?'}) for i in range(program_len) ]

        if sum( [ 1 for b in buckets if len(b) > 1] ) == 0:
            print(program_len)
            break
    