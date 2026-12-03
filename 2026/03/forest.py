from utils import read_input, run, subtract, add, rot90
from collections import defaultdict
from itertools import combinations


FNAME = "03/input.txt"

Tree = tuple[int, int]


def parse_input(input_file):
    data = read_input(input_file, parse_chunk=list)
    trees = set()
    trees_by_row = defaultdict(list)
    trees_by_col = defaultdict(list)
    for i, row in enumerate(data):
        for j, point in enumerate(row):
            if point == '#':
                tree = (i, j)
                trees.add(tree)
                trees_by_row[i].append(tree)
                trees_by_col[j].append(tree)

    return trees, trees_by_row, trees_by_col


##########
# PART 1 #
##########

def skip_util(tree: Tree, trees: list[Tree]) -> list[Tree]:
    return trees[trees.index(tree)+1:]


def count_squares(top_left: Tree, trees_by_row: dict[Tree, list[Tree]], trees_by_col: dict[Tree, list[Tree]]):
    x, _ = top_left
    total = 0
    for top_right in skip_util(top_left, trees_by_row[x]):
        side_length = top_right[1] - top_left[1]
        bottom_left_canditate = (top_left[0] + side_length, top_left[1])
        bottom_right_canditate = (bottom_left_canditate[0], top_right[1])
        if bottom_left_canditate in trees_by_row[bottom_left_canditate[0]] and bottom_right_canditate in trees_by_row[bottom_right_canditate[0]]:
            total += 1
    return total


def part_one(input_file):
    trees, trees_by_row, trees_by_col = parse_input(input_file)
    return sum(count_squares(top_left, trees_by_row, trees_by_col) for top_left in trees)


##########
# PART 2 #
##########


def part_two(input_file):
    trees, _, _ = parse_input(input_file)
    seen = set()

    for t1, t2 in combinations(sorted(trees, key=lambda x: (x[0], x[1])), 2):
        side = subtract(t2, t1)
        t3 = add(t1, rot90(side))
        t4 = add(t2, rot90(side))
        if t3 in trees and t4 in trees:
            square = frozenset({t1, t2, t3, t4})
            seen.add(square)

    return len(seen)


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
