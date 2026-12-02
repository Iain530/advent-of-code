from utils import read_input, run
from collections import Counter


FNAME = "02/input.txt"


##########
# PART 1 #
##########

def sequence():
    while True:
        for waypoint in 'roygbv':
            yield waypoint


def calculate_distance(program):
    pointer = 0
    distance = 0
    waypoints = sequence()
    current = next(waypoints)

    def move():
        nonlocal distance, current
        distance += 1
        current = next(waypoints)

    while True:
        move()
        if program[pointer] == current:
            pointer += 1
        if pointer >= len(program):
            return distance


def part_one(input_file):
    program = read_input(input_file, parse_chunk=str)[0]
    print(len(program))
    return calculate_distance(program)


##########
# PART 2 #
##########


def part_two(input_file):
    program = read_input(input_file, parse_chunk=str)[0]
    counts = Counter(program)
    new_program = ''.join(w * counts[w] for w in 'rvbgyo')
    return calculate_distance(new_program)


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
