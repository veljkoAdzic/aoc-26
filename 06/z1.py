
FILE = 'test.txt'
FILE = 'test2.txt'
FILE = 'input.txt'

def redcution_method(cons:dict[int, set]):
    active = cons.copy()

    while len(active) > 1:
        to_remove = { k for k in active.keys() if len(active[k]) < 4 }

        keys = [k for k in active.keys()]
        for k in keys:
            if k in to_remove:
                active.pop(k)
            else:
                active[k] = active[k].difference(to_remove)

    print(list(active.keys())[0])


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


    redcution_method(cons)
