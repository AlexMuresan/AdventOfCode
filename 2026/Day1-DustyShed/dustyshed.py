def solve_part1(input_list: list, top_n:int) -> list[int]:
    freq_dict = {}

    for i in input_list:
        if i in freq_dict:
            freq_dict[i] += 1
        else:
            freq_dict[i] = 1

    ranked = sorted(freq_dict.items(), key=lambda item: item[1], reverse=True)
    return [item_id for item_id, count in ranked[:top_n]]


def solve_part2(input_list: list, last_n:int) -> list[int]:
    freq_dict = {}

    for i in input_list:
        if i in freq_dict:
            freq_dict[i] += 1
        else:
            freq_dict[i] = 1

    ranked = sorted(freq_dict.items(), key = lambda item: item[1], reverse=False)
    return [item_id for item_id, count in ranked[:last_n]]


with open("input.txt", 'r', encoding='utf-8') as f:
    ids = [int(line) for line in f]


top_ids = solve_part1(ids, 3)
acc = 1

for i in top_ids:
    acc *= i

print(acc)

last_ids = solve_part2(ids, 3)
acc = 1

for i in last_ids:
    acc *= i

print(acc)
