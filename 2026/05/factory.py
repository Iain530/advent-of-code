from utils import read_input, run
from functools import cache
from collections import deque


FNAME = "05/input.txt"


##########
# PART 1 #
##########

def bksp(display: str) -> str:
    res = display[0:-1]
    if len(res) == 0:
        return '0'
    return res


def octal(display: str) -> str:
    return oct(int(display)) [2:]


def mul(display: str, value: int) -> str:
    return str(int(display) * value)


def div(display: str, value: int) -> str:
    return str(int(display) // value)


def replace(display: str, a: str, b: str) -> str:
    return str(int(display.replace(a, b)))


def append(display: str, a: str) -> str:
    return str(int(display + a))


def apply(display: str, btn: str) -> str:
    if btn == 'oct':
        return octal(display)

    if btn == 'bksp':
        return bksp(display)

    if '->' in btn:
        return replace(display, *btn.split('->'))

    if '*' in btn:
        return mul(display, int(btn.lstrip('*')))

    if '/' in btn:
        return div(display, int(btn.lstrip('/')))

    return append(display, btn)



def part_one(input_file):
    buttons = read_input(input_file, separator=' ', parse_chunk=lambda btn: btn.strip('[]'))
    seen = set()

    @cache
    def solve(display: str, remaining: int = 3) -> int:
        seen.add(int(display))
        if remaining == 0:
            return

        for btn in buttons:
            solve(apply(display, btn), remaining - 1)

    solve('0')
    return sum(seen)


##########
# PART 2 #
##########


def part_two(input_file):
    buttons = read_input(input_file, separator=' ', parse_chunk=lambda btn: btn.strip('[]'))
    seen = {0}

    queue = deque()
    queue.append('0')

    while queue:
        display = queue.popleft()

        for btn in buttons:
            res = apply(display, btn)
            if len(res) <= 4 and int(res) not in seen:
                seen.add(int(res))
                queue.append(res)

    return sum(seen)


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
