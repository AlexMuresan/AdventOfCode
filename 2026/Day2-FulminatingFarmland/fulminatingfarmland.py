def read_program(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as f:
        program = f.read()

    return program

def generate_waypoints(pattern: str = 'roygbv', repeats: int = 10) -> str:
    return pattern*repeats

def calculate_distance(
        file_path: str|None = None, 
        starting_waypoint: str = 'r', 
        pattern: str = 'roygbv',
        program_str: str|None = None ) -> int:

    if file_path:
        program = read_program(file_path)
    else:
        program = program_str
    
    pattern_len = len(pattern)

    distance = 0

    current_pos = starting_waypoint

    if program:
        for waypoint in program:
            current_pos_idx = pattern.index(current_pos)
            waypoint_idx = pattern.index(waypoint)

            if waypoint_idx > current_pos_idx:
                distance += waypoint_idx - current_pos_idx
            else:
                distance += pattern_len + waypoint_idx - current_pos_idx

            current_pos = waypoint

    return distance


def rearrange_program(file_path: str, pattern: str = 'roygbv') -> int:
    program = read_program(file_path)

    values = {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    let_val_pair = sorted([(letter, values[letter]) for letter in program], key=lambda item: item[1], reverse=True)
    rearraranged = ''.join([pair[0] for pair in let_val_pair])
    return calculate_distance(program_str=rearraranged)


    

# print(calculate_distance("input.txt"))
# print(calculate_distance("test_1.txt"))
# print(calculate_distance("test_2.txt"))
# print(calculate_distance("test_3.txt"))
# print(calculate_distance("test_4.txt"))

# program = input("Input program: ").strip()
# print(calculate_distance(program_str=program))

print(rearrange_program("input.txt"))

