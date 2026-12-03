
"""
Find the 3 most common numbers and multiply them. 
"""

FILE_NAME = 'input.txt'
N = 3

IS_TASK_1 = False

if __name__ == '__main__':
    with open(FILE_NAME, 'r') as f:
        input = [ int(row) for row in f.read().splitlines()]

    stats = dict()


    most_common = []

    for num in input:
        count = stats.get(num, 0)
        stats[num] = count+1


    top_n_items = sorted(stats.items(), key= lambda item: item[1], reverse=IS_TASK_1)[:N]

    res = 1

    for key, _ in top_n_items:
        res *= key

    print(res)
        
    
