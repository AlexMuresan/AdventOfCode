def read_program(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as f:
        program = f.read()

    return program

def generate_waypoints(pattern: str = 'roygbv', repeats: int = 10) -> str:
    return pattern*repeats

def calculate_distance(file_path: str, starting_waypoint: str = 'r', pattern: str = 'roygbv'):
    program = read_program(file_path)
    pattern_len = len(pattern)

    for waypoint in program:
        
    
    

print(len(read_program("input.txt")))
print(generate_waypoints(repeats=2))