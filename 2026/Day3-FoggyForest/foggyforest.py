import sys

def load_map(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as f:
        tree_map = f.readlines()

    tree_map = [line.strip() for line in tree_map]

    return tree_map


def istree(item: str) -> bool:
    if item == '#':
        return True
    else:
        return False


def count_squares(file_path:str):
    print(file_path)
    printer = False
    tree_map = load_map(file_path)

    map_w, map_h = len(tree_map[0]), len(tree_map)

    print(map_w, map_h)

    # defining square spacings
    # spacing starts from 0 (trees are next to each other)
    # and goes to width - 1 since the first and last places
    # are covered by trees
    
    spacings = [i for i in range(1, map_w)]

    # iterate through thee trees
    # for each tree search if it forms a square defined by
    # each type of spacing

    square_counter = 0

    for spacing in spacings:
        for i in range(map_w-spacing):
            for j in range(map_h-spacing):
                if tree_map[i][j] == '.':
                    continue
                elif tree_map[i][j] == "#":
                        # Normal squares
                        # upper left corner
                        u_left_corner = tree_map[i][j]   
                        
                        # upper right corner
                        u_right_corner = tree_map[i][j+spacing] 

                        # lower left corner
                        l_left_corner = tree_map[i+spacing][j]  
                        
                        # lower right corner
                        l_right_corner = tree_map[i+spacing][j+spacing]

                        if (
                            istree(u_left_corner) 
                            and istree(u_right_corner) 
                            and istree(l_left_corner) 
                            and istree(l_right_corner)
                        ):
                            square_counter += 1
                            if printer:
                                print("Found Regular Tree")
                                print(f"Spacing: {spacing}")
                                print(
                                    f"\t{(i, j)}{(i, j+spacing)}"
                                    f"\n\t{(i+spacing, j)}{(i+spacing, j+spacing)}"
                                )
                                print(
                                    f"\t{u_left_corner}{u_right_corner}"
                                    f"\n\t{l_left_corner}{l_right_corner}"
                                )

    whacky_spacings = []
    for i in range(1, map_w):
        for j in range(1, map_w):
            whacky_spacings.append((i, j))

    # (0, 1) (1, 4) | (0, 1) (i+1, j+3)
    # (3, 0) (4, 3) | (i+3, j-1) (i+(3+1), j-(1-3))

    # Spacing (2, 2)
    # (0, 2) (2, 4) | (0, 2) (i+2, j+2) 
    # (2, 0) (4, 2) | (i+2, j-2) (i+2+2, j-(2-2))

    # Spacing (4, 2)
    # (0, 4) (4, 6) | (0, 4) (i+4, j+2)
    # (2, 0) (6, 2) | (i+2, j-4) (i+2+4, j-(4-2))

    # Spacing (1, 2)
    # (0, 2) (1, 4) | (0, 2) (i+1, j+2)
    # (2, 1) (3, 3) | (i+2, j-1) (i+(2+1), j-(2-1))



    for spacing_a, spacing_b in whacky_spacings:
        for i in range(map_w):
            for j in range(map_h):
                if tree_map[i][j] == '.':
                    continue
                elif tree_map[i][j] == "#":
                        # Whacky squares
                        
                        if (
                            i+(spacing_a+spacing_b) < map_w 
                            and i+spacing_a < map_w
                            and i+ spacing_b < map_w
                            and j+ spacing_b < map_h
                            and (j-spacing_a) >= 0
                            and j-(spacing_a-spacing_b) >= 0
                            ):
                            corner_1 = tree_map[i][j]
                            corner_2 = tree_map[i+spacing_a][j+spacing_b] 
                            corner_3 = tree_map[i+spacing_b][j-spacing_a]
                            corner_4 = tree_map[i+(spacing_a+spacing_b)][j-(spacing_a-spacing_b)]
                            # if printer:
                            #     print("Testing Tree")
                            #     print(f"Spacing: {spacing_a, spacing_b}")
                            #     print(
                            #         f"\t{(i, j)}{(i, j+spacing_b)}"
                            #         f"\n\t{(i+spacing_a, j)}{(i+spacing_a, j+spacing_b)}"
                            #     )
                            #     print(
                            #         f"\t{corner_1}{corner_2}"
                            #         f"\n\t{corner_3}{corner_4}"
                            #     )
                        else:
                            continue

                        if (
                            istree(corner_1) 
                            and istree(corner_2) 
                            and istree(corner_3) 
                            and istree(corner_4)
                        ):
                            square_counter += 1
                            if printer:
                                print("Found Whacky Tree")
                                print(f"Spacing: {spacing_a, spacing_b}")
                                print(
                                    f"\t{(i, j)}{(i+spacing_a, j+spacing_b)}"
                                    f"\n\t{(i+spacing_b, j-spacing_a)}{i+(spacing_a+spacing_b),j-(spacing_a-spacing_b)}"
                                )
                                print(
                                    f"\t{corner_1}{corner_2}"
                                    f"\n\t{corner_3}{corner_4}"
                                )

    print(square_counter)


count_squares(sys.argv[1])


