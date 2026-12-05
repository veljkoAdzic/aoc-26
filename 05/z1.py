
# Assuming A in instructions is < 10

# [A]
def inst_append(curr:int, A:int):
    return curr * 10 + A

# [*A]
def inst_mult(curr:int, A:int):
    return curr * A

# [/A]
def inst_div(curr:int, A:int):
    return curr // A

# [A->B]
def inst_replace(curr:int, A:int, B:int):
    val = str(curr)

    val = val.replace(str(A), str(B))

    return int(val)

# [oct]
def inst_octal(curr:int):
    return int(format(curr, 'o'))

# [bksp]
def inst_backspace(curr:int):
    return curr // 10

def is_number(s):
    try:
        int(s)
        return True
    except ValueError:
        return False

def execute_instruction(instruction:str, curr:int):
    instruction = instruction.strip()
    instruction = instruction.removeprefix('[')
    instruction = instruction.removesuffix(']')

    if instruction == 'oct':
        return inst_octal(curr)
    elif instruction == 'bksp':
        return inst_backspace(curr)
    elif instruction.startswith('*'):
        return inst_mult(curr, int(instruction[1:]))
    elif instruction.startswith('/'):
        return inst_div(curr, int(instruction[1:]))
    elif is_number(instruction):
        return inst_append(curr, int(instruction))
    elif instruction.find('->') > -1:
        A, B = instruction.split('->')[:2]
        return inst_replace(curr, int(A), int(B))
    else:
        print(f"BAD INSTRUCTION! {instruction}")
        return curr


INSTRUCTIONS = '[9] [*9] [/2] [1->9] [oct] [bksp]' # TEST SET 

instruction_set = INSTRUCTIONS.split(' ')



if __name__ == '__main__':

    res = 0
    seen = {0}

    for i in range(len(instruction_set)):
        
        curr_i = execute_instruction(instruction_set[i], 0)
        if curr_i not in seen:
            res += curr_i
            seen.add(curr_i)
            print(curr_i, instruction_set[i])

        for j in range(len(instruction_set)):
            curr_j = execute_instruction(instruction_set[j], curr_i)
            if curr_j not in seen:
                res += curr_j
                seen.add(curr_j)
                print(curr_j, instruction_set[i], instruction_set[j])

            for k in range(len(instruction_set)):



                curr_k = execute_instruction(instruction_set[k], curr_j)
                if curr_k not in seen:
                    res += curr_k
                    seen.add(curr_k)
                    print(curr_k, instruction_set[i], instruction_set[j], instruction_set[k])


    print( res )




        


    