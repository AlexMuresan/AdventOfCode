import sys
import re


def load_instructions(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as f:
        instructions = [line.strip() for line in f.readlines()]

    return instructions


def find_corners(connections: dict) -> list[int]:
    sorted_connections = sorted(
        connections.items(), key=lambda items: len(items[1]), reverse=False)

    return [corner[0] for corner in sorted_connections[:4]]


def find_distances(connections: dict, distances: dict, to_be_visited: list[int]):
    next_to_be_visited = []
    for next_visit in to_be_visited:
        neighbours = connections[next_visit]
        for neighbour in neighbours:
            if neighbour not in distances:
                distances[neighbour] = distances[next_visit] + 1
                next_to_be_visited.append(neighbour)

    if len(next_to_be_visited) == 0:
        return distances
    else:
        return find_distances(connections, distances, next_to_be_visited)

def find_coordinates(instructions: list[str], 
                     starting_coordinates: list[list[int]],
                     target_id: int) -> tuple[int, int]:

    connections = {}
    
    for line in instructions:
        source, destinations = line.split('-')
        
        for destination in destinations.split(','):
            source = int(source)
            destination = int(destination)

            if source in connections:
                connections[source].append(destination)
            else:
                connections[source] = [destination]

            if destination in connections:
                connections[destination].append(source)
            else:
                connections[destination] = [source]

    corners = find_corners(connections)
    corner_alignment_dict = {}
    
    for corner in corners:
        distance = find_distances(
                connections, distances={corners[0]: 0}, to_be_visited=[corners[0]])[corner]
        corner_alignment_dict[(corners[0], corner)] = distance

    corner_alignment_list = sorted(corner_alignment_dict.items(), key=lambda item: item[1])
    aligned_corners = corner_alignment_list[1], corner_alignment_list[2]

    corner_a = aligned_corners[0][0][0]
    corner_b = aligned_corners[0][0][1]

    corner_a_coords = (0, 0)
    corner_b_coords = (aligned_corners[0][1], 0)
    edge_length = aligned_corners[0][1]

    distances_from_a = find_distances(connections, {corner_a: 0}, to_be_visited=[corner_a])
    distances_from_b = find_distances(connections, {corner_b: 0}, to_be_visited=[corner_b])

    d_a = distances_from_a[target_id]
    d_b = distances_from_b[target_id]

    d_a_1 = distances_from_a[1]
    d_b_1 = distances_from_b[1]

    d_a_2 = distances_from_a[2]
    d_b_2 = distances_from_b[2]

    d_a_3 = distances_from_a[3]
    d_b_3 = distances_from_b[3]

    x_1 = (d_a_1 - d_b_1 + edge_length) // 2
    y_1 = d_a_1 - x_1

    x_2 = (d_a_2 - d_b_2 + edge_length) // 2
    y_2 = d_a_2 - x_2

    x_3 = (d_a_3 - d_b_3 + edge_length) // 2
    y_3 = d_a_3 - x_3

    x = (d_a - d_b + edge_length) // 2
    y = d_a - x

    print(target_id, (x, y))
    print(1, (x_1, y_1), starting_coordinates[0])
    print(2, (x_2, y_2), starting_coordinates[1])
    print(3, (x_3, y_3), starting_coordinates[2])
    

    
def find_center(instructions: list[str]):
    connections = {}
    
    for line in instructions:
        source, destinations = line.split('-')
        
        for destination in destinations.split(','):
            source = int(source)
            destination = int(destination)

            if source in connections:
                connections[source].append(destination)
            else:
                connections[source] = [destination]

            if destination in connections:
                connections[destination].append(source)
            else:
                connections[destination] = [source]
    
    corners = find_corners(connections)
    corner_distances = {}
    for corner in corners:
        corner_distances[corner] = find_distances(
            connections, distances={corner: 0}, to_be_visited=[corner])

    for lightID in connections:
        light_set = set()
        for corner in corner_distances:
            light_set.add(corner_distances[corner][lightID])

        if len(light_set) == 1:
            return lightID

    return corner_distances

input_path = sys.argv[1] if len(sys.argv) >=2 else None
if input_path == None: 
    print("No input file path provided")
else: 
    instructions = load_instructions(input_path)
    # print(find_center(instructions))
    # print(find_coordinates(instructions, [[47, 30], [29, 59], [56, 35]], 2026))
    print(find_coordinates(instructions, [[11, 20], [10, 22], [12, 20]], 7))

