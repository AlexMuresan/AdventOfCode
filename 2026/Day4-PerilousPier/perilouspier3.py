import sys

def load_barcodes(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as f:
        barcodes = f.readlines()

    return [barcode.strip() for barcode in barcodes]

def load_full_barcode(file_path: str) -> str:
    barcodes = load_barcodes(file_path)

    return ''.join(barcodes)


def minimum_steps(barcode: str) -> int:
    for period in range(1, len(barcode) + 1):
        instructions = ["?"] * period

        conflict = False
        for index, color in enumerate(barcode):
            slot = index % period
            
            if color == "?":
                continue

            if instructions[slot] != "?" and instructions[slot] != color:
                conflict = True
                break

            instructions[slot] = color

        if conflict == False:
            return period

    return 0


def instructions_total(barcodes: list[str]) -> int:
    return sum(minimum_steps(barcode) for barcode in barcodes)

file_path = sys.argv[1]
barcodes = load_barcodes(file_path)
barcode = load_full_barcode(file_path)
print(instructions_total(barcodes))
print(minimum_steps(barcode))