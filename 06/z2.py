# NOTE: The solution doesn't work

FILE = 'test.txt'
# FILE = 'test2.txt'
# FILE = 'input.txt'


TARGET = 2026
COORDS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

# TEST COORDS
TARGET = 2
COORDS = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20)
}

def menhaten_dist_fill(cons:dict[int, set], start:int, data:dict[int, dict]):
    seen = set()
    
    queue = [(start, 0)]

    while len(queue) != 0:
        v, d = queue.pop(0)

        if v in seen:
            continue
        
        info = data.get(v, {})
        info[f'delta_{start}'] = d
        data[v] = info

        seen.add(v)

        for neig in cons[v]:
            queue.append((neig, d+1))

X_INDEX, Y_INDEX = 0, 1

def get_relative_coords(info:dict, pc:int, sc:int):
    row = ( info[f'delta_{pc}'] + info[f'delta_{sc}'] ) // 2
    col = info[f'delta_{pc}'] - row + 2

    return (row, col)

if __name__ == '__main__':

    with open(FILE, 'r') as f:
        connections = f.read().splitlines()


    cons = dict()

    for line in connections:
        _light, _conected = line.split('-')

        conected = [ int(l) for l in _conected.split(',')]
        light = int(_light)

        light_set:set = cons.get(light, set())
        light_set.update(conected)
        cons[light] = light_set

        for c in conected:
            c_set:set = cons.get(c, set())
            c_set.add(light)
            cons[c] = c_set


    # find corners
    corners = [ k for k in cons.keys() if len(cons[k]) == 2]
    data = {}

    prime_corner = corners[0]

    # fill first delta
    menhaten_dist_fill(cons, prime_corner, data)

    # choose second corner
    second_corner = None
    sc_dist = None
    for c in corners[1:]:
        d = data[c][f'delta_{prime_corner}']

        if sc_dist == None or sc_dist > d:
            second_corner = c
            sc_dist = d

    # fill second delta
    menhaten_dist_fill(cons, second_corner, data)

    SIZE = data[second_corner][f'delta_{prime_corner}'] + 1

    # calc relative coords for 1, 2, TARGET

    RELATIVE_COORDS = {
        i: get_relative_coords(data[i], prime_corner, second_corner)
        for i in [1, 2, TARGET]
    }
    

    dx_r12 = RELATIVE_COORDS[2][X_INDEX] - RELATIVE_COORDS[1][X_INDEX]
    dy_r12 = RELATIVE_COORDS[2][Y_INDEX] - RELATIVE_COORDS[1][Y_INDEX]
    dx_a12 = COORDS[2][X_INDEX] - COORDS[1][X_INDEX]
    dy_a12 = COORDS[2][Y_INDEX] - COORDS[1][Y_INDEX]

    is_rotated = abs(dx_r12) != abs(dx_a12) or abs(dy_r12) != abs(dy_a12) 

    if is_rotated:
        for k in RELATIVE_COORDS.keys():
            c = RELATIVE_COORDS[k]
            RELATIVE_COORDS[k] = (SIZE - c[Y_INDEX] + 1, c[X_INDEX])

        dx_r12 = RELATIVE_COORDS[2][X_INDEX] - RELATIVE_COORDS[1][X_INDEX]
        dy_r12 = RELATIVE_COORDS[2][Y_INDEX] - RELATIVE_COORDS[1][Y_INDEX]
            

    modx = 1 if (dx_r12 * dx_a12) >= 0 else -1
    mody = 1 if (dy_r12 * dy_a12) >= 0 else -1 # FF = F | FT = T | TF = T | TT = F

    dx = (COORDS[1][X_INDEX] - RELATIVE_COORDS[1][X_INDEX]) * modx 
    dy = (COORDS[1][Y_INDEX] - RELATIVE_COORDS[1][Y_INDEX]) * mody 

    print("TARGET:", TARGET)
    print("RELATIVE:", RELATIVE_COORDS[TARGET])

    print(RELATIVE_COORDS[TARGET][X_INDEX] +dx, RELATIVE_COORDS[TARGET][Y_INDEX] + dy)
