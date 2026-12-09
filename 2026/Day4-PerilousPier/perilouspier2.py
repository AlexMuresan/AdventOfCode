import sys

def load_barcodes(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as f:
        barcodes = f.readlines()

    return [barcode.strip() for barcode in barcodes]


def minimum_instructions(barcode:str) -> int:
    for period in range(1, len(barcode) + 1):
        instructions = ["?"] * period

        for index, color in enumerate(barcode):
            if color == "?":
                continue

            slot = index % period
            if instructions[slot] != "?" and instructions[slot] != color:
                break

            instructions[slot] = color
        else:
            return period

    return 0

def repair_steps(barcodes: list[str]) -> int:
    return sum(minimum_instructions(barcode) for barcode in barcodes)

file_path = sys.argv[1]
barcodes = load_barcodes(file_path)
print(repair_steps(barcodes))
    