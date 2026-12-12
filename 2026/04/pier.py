from utils import read_input, run
from functools import reduce
from operator import eq


FNAME = "04/input.txt"


##########
# PART 1 #
##########


def can_reproduce_barcode(instructions: str, barcode: str) -> bool:
    repeat = len(instructions)
    for i, _ in enumerate(instructions):
        pieces = barcode[i::repeat]
        if len(set(pieces) - {'?'}) > 1:
            return False
        
    return True


def min_instructions(barcode: str) -> int:
    for i in range(len(barcode)):
        instructions = barcode[0:i+1]
        if can_reproduce_barcode(instructions, barcode):
            return len(instructions)
    raise Exception(f'cant find instructions for {barcode}')


def part_one(input_file):
    barcodes = read_input(input_file, parse_chunk=str)
    return sum(min_instructions(b) for b in barcodes)


##########
# PART 2 #
##########


def part_two(input_file):
    barcode = ''.join(read_input(input_file, parse_chunk=str))
    return min_instructions(barcode)


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
