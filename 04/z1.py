FILE = 'input.txt'
# FILE = 'test.txt'

if __name__ == '__main__':
    with open(FILE, 'r') as f:
        barcodes = f.read().splitlines()

    count = 0

    for barcode in barcodes:
        for program_len in range(1, len(barcode)+1):
            mask = [set() for _ in range(program_len)]

            for i, ch in enumerate(barcode):
                mask_ind = i % program_len
                mask[mask_ind].add(ch)

            if sum([1 for s in mask if len(s.difference({'?'})) > 1]) == 0:
                count += program_len
                break

    print(count)