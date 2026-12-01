from utils import read_input, run
from collections import Counter
from functools import reduce
from operator import mul


FNAME = "01/input.txt"


##########
# PART 1 #
##########


def part_one(input_file):
    ids = read_input(input_file, parse_chunk=int)
    id_counts = Counter(ids)
    top_3_ids = [c[0] for c in id_counts.most_common(3)]
    return reduce(mul, top_3_ids, 1)


##########
# PART 2 #
##########


def part_two(input_file):
    ids = read_input(input_file, parse_chunk=int)
    id_counts = Counter(ids)
    bottom_3_ids = [c[0] for c in id_counts.most_common()[::-1][:3]]
    return reduce(mul, bottom_3_ids, 1)


if __name__ == '__main__':
    run(part_one, part_two, FNAME)
