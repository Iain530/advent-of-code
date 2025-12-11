from utils import read_input, run
from functools import cache


FNAME = "11/input.txt"


def parse_line(line: str) -> tuple[str, list[str]]:
    device, *connections = line.split()
    return device.rstrip(':'), connections


def build_map(devices: list[tuple[str, list[str]]]) -> dict[str, set[str]]:
    return {n: set(c) for n, c in devices}


##########
# PART 1 #
##########
    


def part_one(input_file):
    device_map = build_map(read_input(input_file, parse_chunk=parse_line))

    def paths(current) -> int:
        if current == 'out':
            return 1
        
        return sum(paths(device) for device in device_map[current])
    
    return paths('you')


##########
# PART 2 #
##########


def part_two(input_file):
    device_map = build_map(read_input(input_file, parse_chunk=parse_line))

    @cache
    def paths(current, fft=False, dac=False) -> int:
        if current == 'out':
            return 1 if fft and dac else 0
        
        return sum(paths(device, fft or current == 'fft', dac or current == 'dac') for device in device_map[current])
    
    return paths('svr')


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
