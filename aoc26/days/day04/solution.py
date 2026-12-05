def required_instructions(partial_barcode: str) -> int:
    known = {i: c for i, c in enumerate(partial_barcode) if c != "?"}
    for n_instructions in range(1, len(partial_barcode) + 1):
        slots = {}
        for i, c in known.items():
            if slots.setdefault(i % n_instructions, c) != c:
                break
        else:
            return n_instructions

    return 0


def part1(data: str):
    return sum(
        required_instructions(partial_barcode) for partial_barcode in data.split()
    )


def part2(data: str):
    big_barcode = data.replace("\n", "")
    return required_instructions(big_barcode)
