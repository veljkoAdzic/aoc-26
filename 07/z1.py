FILE = 'input.txt'
# FILE = 'test.txt'


LERP_DEPENDACY = 'LERP'
OFFS_DEPENDACY = 'OFFSET'

TARGET = 'SHOVEL'

def parse_instruction(inst:str):
    #  0     1    2        3       4    5
    # <POS> is at        <COORDS>
    # <POS> is between   <P1>     and  <P2>
    # <POS> is <OFFSET>  from     <P2>
    parts = inst.split(' ')

    pos = parts[0]

    if parts[2] == 'at':
        x, y = parts[3].split(',')
        return pos, ( int(x), int(y) ), None
    elif parts[2] == 'between':
        return pos, None, (LERP_DEPENDACY, parts[3], parts[5])
    else:
        dx, dy = parts[2].split(',')
        return pos, None, (OFFS_DEPENDACY, parts[4], ( int(dx), int(dy) ))

def resolve_dependancy(coords:dict, instructions):
    d_type, dep_a, dep_b = instructions

    if d_type == LERP_DEPENDACY:
        c_a = coords[dep_a]
        c_b = coords[dep_b]
        return (c_a[0] + c_b[0]) // 2, (c_a[1] + c_b[1]) // 2 
    elif d_type == OFFS_DEPENDACY:
        c_a = coords[dep_a]
        return (c_a[0] + dep_b[0], c_a[1] + dep_b[1])

    raise "INVALID TYPE"

if __name__ == '__main__':
    with open(FILE, 'r') as f:
        instructions = f.read().splitlines()

    coords = dict()
    dependacies = dict()

    for inst in instructions:
        pos, coord, dep = parse_instruction(inst) 

        # given dependacy
        if dep is None:
            coords[pos] = coord
            continue

        dep_type, dep_a, dep_b = dep

        dep_set = { dep_a }
        if dep_type == LERP_DEPENDACY:
            dep_set.add(dep_b)

        dependacies[pos] = (dep_set, dep)


    print("TARGET:", dependacies[TARGET])

    whiles, resolutions = 0, 0

    while TARGET not in coords:
        whiles += 1

        known_pos = set(coords.keys())
        to_remove = set()

        for depending_pos, dep_data in dependacies.items():
            dep_on, dep_instruction = dep_data

            # just in case 
            if depending_pos in known_pos:
                to_remove.add(depending_pos)
                continue

            # check if can be resolved
            if known_pos.issuperset(dep_on):
                coord = resolve_dependancy(coords, dep_instruction)
                coords[depending_pos] = coord
                to_remove.add(depending_pos)

        # remove resolved
        for pos in to_remove:
            dependacies.pop(pos)

        resolutions += len(to_remove)

        if len(to_remove) == 0:
            print(dependacies)
            raise "ERROR"


    print("\nResult:", TARGET, '=', coords[TARGET])            
    print("Whiles:", whiles, "| Resolutions:", resolutions)




