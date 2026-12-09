import os
import sys

def load_barcodes(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as f:
        barcodes = f.readlines()

    return [barcode.strip() for barcode in barcodes]

def count_letters(barcode: str) -> int:
    count = 0
    for letter in barcode:
        if letter.isalpha():
            count += 1

    return count

def find_sequence_length(barcode) -> tuple[int, int, int]:
    start_idx = -1
    end_idx = -1

    for idx, letter in enumerate(barcode):
        if letter.isalpha() and start_idx == -1:
            start_idx = idx
        if letter.isalpha() and start_idx != -1:
            end_idx = idx

    return (start_idx, end_idx, end_idx - start_idx + 1)


def repair_steps(barcodes: list[str]) -> int:
    steps = 0

    for barcode in barcodes:
        barcode_steps = 0
        q_count = barcode.count("?")
        let_count = count_letters(barcode)
        start_idx, end_idx, seq_len = find_sequence_length(barcode)

        if q_count == 0 or q_count == 1:
            barcode_steps += len(set(barcode.replace("?", "")))

        if let_count == 0 or let_count == 1:
            barcode_steps += 1

        if q_count > 1 and let_count > 1:
            # barcode_steps += len(set(barcode))
            if barcode[start_idx:end_idx+1].count("?") > 1:
                barcode_steps += barcode[start_idx:end_idx+1].count("?")
            else:
                barcode_steps += len(set(barcode))

        # print(
        #     f"{barcode} - {barcode_steps} - {seq_len} - {barcode[start_idx:end_idx+1]}"
        # )
        print(f"{barcode} - {barcode_steps}")
        steps += barcode_steps

    return steps


file = sys.argv[1]

print(repair_steps(load_barcodes(file)))