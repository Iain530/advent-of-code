from utils import read_input, run
from collections import deque
from cachetools import cached
import numpy as np


FNAME = "10/input.txt"

Machine = tuple[list[bool], list[list[int]], list[int]]


def parse_line(line: str) -> Machine:
    lights, *rest = line.split('] ')
    lights = tuple(True if c == '#' else False for c in lights.lstrip('['))

    buttons, *rest = rest[0].split(' {')
    buttons = buttons.rstrip(')').lstrip('(').split(') (')
    buttons = [frozenset(map(int, button.split(','))) for button in buttons]

    joltage = tuple(map(int, rest[0].rstrip('}').split(',')))
    
    return lights, buttons, joltage


##########
# PART 1 #
##########


def press(current, button):
    return tuple(not c if i in button else c for i, c in enumerate(current))


def solve(machine: Machine) -> int:
    target, buttons, _ = machine

    queue = deque()
    seen = set()

    start = (False,) * len(target)
    queue.append((start, 0))
    seen.add(start)

    while queue:
        current, presses = queue.popleft()

        for button in buttons:
            next_lights = press(current, button)
            if next_lights == target:
                return presses + 1
            
            if next_lights not in seen:
                queue.append((next_lights, presses + 1))
                seen.add(next_lights)
    
    raise Exception('Failed to find solution')



def part_one(input_file):
    machines = read_input(input_file, parse_chunk=parse_line)
    return sum(solve(m) for m in machines)


##########
# PART 2 #
##########

def press_joltage(current, button):
    return tuple(c+1 if i in button else c for i, c in enumerate(current))


def solve_joltage(machine: Machine) -> int:
    _, buttons, target = machine

    queue = deque()
    seen = dict()

    start = (0,) * len(target)
    queue.append((start, 0))
    seen[start] = 0

    while queue:
        current, presses = queue.popleft()
        
        if target in seen and presses >= seen[target]:
            continue

        for button in buttons:
            next_lights = press_joltage(current, button)
            next_presses = presses + 1

            if next_lights in seen and seen[next_lights] < next_presses:
                continue

            seen[next_lights] = min(seen.get(next_lights, next_presses), next_presses)
            
            if next_lights == target:
                continue

            elif not any(l > t for l, t in zip(next_lights, target)):
                queue.append((next_lights, next_presses))

    return seen[target]
    # raise Exception('Failed to find solution')


def solve_joltage_rec(machine: Machine) -> int:
    _, buttons, target = machine

    best = np.inf

    @cached(cache={}, key=lambda c, p: c)
    def solve(current, presses):
        nonlocal best
        if presses > best:
            return np.inf

        if current == target:
            best = min(best, presses)
            return 0
        
        # prune when too far from target

        if any(l > t for l, t in zip(current, target)):
            return np.inf
        
        return 1 + min(solve(press_joltage(current, button), presses+1) for button in buttons)

    return solve((0,) * len(target), 0)


def part_two(input_file):
    machines = read_input(input_file, parse_chunk=parse_line)
    res = 0
    for m in machines:
        res += solve_joltage_rec(m)
        print(res)
    # return sum(solve_joltage_rec(m) for m in machines)
    return res


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
