import sys
import re
import itertools

def load_buttons(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as f:
        buttons = f.readline()

    return buttons.strip()

def load_instructions(buttons: str) -> list[str]:
    pattern = re.compile(r"\[[0-9\*\/'->''oct''bksp]*\]")

    instructions = [inst.replace('[', '').replace(']', '') for inst in pattern.findall(buttons)]
    return instructions

def calculate_result(sequence: list[str], start: int = 0) -> int:
    for instruction in sequence:
        if instruction.isdigit():
            if start == 0:
                start += int(instruction)
            else:
                start_str = str(start)
                start_str += instruction
                if len(start_str) > 4:
                    # print(start_str)
                    continue
                start = int(start_str)
            
        elif "/" in instruction:
            start = start // int(instruction.replace("/", ""))
        elif "*" in instruction:
            # print(instruction)
            if start * int(instruction.replace("*", "")) > 9999:
                # print(start * int(instruction.replace("*", "")))
                continue
            start *= int(instruction.replace("*", ""))
        elif "->" in instruction:
            start_str = str(start)
            replacee, replacer = instruction.split("->")
            start_str = start_str.replace(replacee, replacer)
            start = int(start_str)
        elif "bksp" in instruction:
            start_str = str(start)
            if len(start_str) > 1:
                start = int(start_str[:-1])
            else:
                start = 0
        elif "oct" in instruction:
            if int(oct(start)[2:]) > 9999:
                # print(oct(start)[2:])
                continue
            start = int(oct(start)[2:])

    return start

def find_highest_number(instructions: list[str]):
    sequences_combos = [list(itertools.product(instructions, repeat=i)) for i in range(1, 4)]
    sequences_dict = {(): 0}

    for idx, sequences in enumerate(sequences_combos):
        print(f"{idx} out of 5")
        for sequence in sequences:
            result = calculate_result(sequence)

            if result > 0:
                if result not in sequences_dict.values():
                    sequences_dict[sequence] = result

    return sequences_dict

def find_all_reachable_numbers(
        instructions: list[str], 
        sequences: dict[(str), int] = {'': 0},
        results_history = {None}):

    new_sequences = {}
    
    for sequence in sequences:
        for instruction in instructions:
            new_sequence = [*sequence, instruction]
            result = calculate_result(new_sequence)
            if result > 0 and result <= 9999 and result not in results_history:
                new_sequences[tuple(new_sequence)] = result
                results_history.add(result)

    if len(new_sequences) == 0:
        return sequences, results_history

    later_sequences, results_history = find_all_reachable_numbers(
        instructions, new_sequences, results_history)

    return {**sequences, **later_sequences}, results_history

def calculate_sum(sequences) -> int:
    sum = 0
    for sequence, output in sequences.items():
        sum += output

    return sum
            

input_file = sys.argv[1]
instructions = load_instructions(load_buttons(input_file))
sorted_sequences = sorted(find_highest_number(instructions).items(), key=lambda x: x[1], reverse=False)

print(calculate_sum(dict(sorted_sequences)))

all_reachable_sequences, results_history = find_all_reachable_numbers(instructions=instructions, results_history={0})
print(all_reachable_sequences)
print(calculate_sum(all_reachable_sequences))
print(sum([result if result else 0 for result in results_history]))
