from utils import read_input, run, Vector, add, subtract, rot90
from dataclasses import dataclass
import math
import numpy as np


FNAME = "06/input.txt"

@dataclass(init=False)
class Node:
    id: int
    connections: set[int]

    def __init__(self, id: int):
        self.id = id
        self.connections = set()

    def add_connection(self, other: int):
        self.connections.add(other)


def parse_line(line: str) -> tuple[int, set[int]]:
    node_id, rest = line.split('-')
    connections = set(map(int, rest.split(',')))
    return int(node_id), connections


def parse_input(input_file: str) -> dict[int, Node]:
    data = read_input(input_file, parse_chunk=parse_line)
    all_node_ids = set()
    for node_id, connections in data:
        all_node_ids |= {node_id, *connections}

    nodes = {node_id: Node(node_id) for node_id in all_node_ids}
    for n1, connections in data:
        for n2 in connections:
            nodes[n1].add_connection(n2)
            nodes[n2].add_connection(n1)
    return nodes

##########
# PART 1 #
##########


def dijkstra(nodes: dict[int, Node], start: int):
    distances = {n_id: math.inf for n_id in nodes}
    distances[start] = 0
    unvisited = {start}
    visited = set()

    while unvisited:
        current = min(unvisited, key=lambda u: distances[u])

        for neighbour in nodes[current].connections:
            if neighbour not in visited:
                dist = distances[current] + 1
                if dist < distances[neighbour]:
                    distances[neighbour] = dist
                unvisited.add(neighbour)
        
        visited.add(current)
        unvisited.remove(current)

    return distances


def find_corners(nodes: dict[int, Node]):
    return list(filter(lambda n: len(n.connections) == 2, nodes.values()))


def part_one(input_file):
    nodes = parse_input(input_file)
    corners = find_corners(nodes)

    distances = dijkstra(nodes, corners[0].id)
    side_length = min(distances[corners[i].id] for i in range(1, 4))

    candidates = {n_id for n_id, dist in distances.items() if dist == side_length}
    for other_corner in corners[1:]:
        candidates &= {n_id for n_id, dist in dijkstra(nodes, other_corner.id).items() if dist == side_length}

        if len(candidates) == 1:
            break

    return candidates.pop()



##########
# PART 2 #
##########


def possible_coords(start: Vector, distance: int) -> set[Vector]:
    possible = set()
    a = 0
    b = distance
    for offset in range(distance+1):
        v = (a+offset, b-offset)

        possible.add(add(start, v))
        possible.add(add(start, rot90(v)))
        possible.add(add(start, rot90(rot90(v))))
        possible.add(add(start, rot90(rot90(rot90(v)))))

    return possible


def magnitude(v: Vector) -> int:
    return sum(map(abs, v))


def is_same_side(candidates1: set[Vector], candidates2: set[Vector]) -> bool:
    all_x = {x for x, _ in candidates1 | candidates2}
    all_y = {y for _, y in candidates1 | candidates2}
    return bool(all_x & all_y)


def is_orthogonal(v1: Vector, v2: Vector) -> bool:
    x1, y1 = v1
    x2, y2 = v2
    return x1 == x2 or y1 == y2


def pair_orthogonal_coords(c1s: set[Vector], c2s: set[Vector]) -> list[tuple[Vector, Vector]]:
    c2s_list: list = sorted(c2s, key=lambda c: c)
    res = list()
    for c1 in c1s:
        res.append((c1, next(c2 for c2 in  c2s_list if is_orthogonal(c1, c2))))

    return res


def match_corner_coords(candidates1: set[Vector], candidates2: set[Vector], side_length: int) -> tuple[Vector, Vector]:
    if not is_same_side(candidates1, candidates2):
        return None

    inline_coords = pair_orthogonal_coords(candidates1, candidates2)
    return next(pair for pair in inline_coords if magnitude(subtract(*pair)) == side_length)



def find_corner_candidates(corner: Node, nodes: dict[int, Node], reference_nodes: list[Node], reference_coords: list[Vector]) -> set[Vector]:
    distances = [dijkstra(nodes, n.id)[corner.id] for n in reference_nodes]
    candidates = possible_coords(reference_coords[0], distances[0])

    for coord, dist in zip(reference_coords[1:], distances[1:]):
        candidates &= possible_coords(coord, dist)

    return candidates



def find_corner_coords(nodes: dict[int, Node], reference_nodes: list[Node], reference_coords: list[Vector]) -> list[tuple[Node, Vector]]:
    corners = find_corners(nodes)
    distances = dijkstra(nodes, corners[0].id)
    side_length = min(distances[corners[i].id] for i in range(1, 4))
    corners = sorted(corners, key=lambda c: distances[c.id])
    corner_candidates = [find_corner_candidates(c, nodes, reference_nodes, reference_coords) for c in corners]

    c1, c2 = match_corner_coords(corner_candidates[0], corner_candidates[1], side_length)
    c3, c4 = match_corner_coords(corner_candidates[2], corner_candidates[3], side_length)

    corner_coords = [c1, c2, c3, c4]
    return list(zip(corners, corner_coords))


def part_two(input_file: str):
    nodes = parse_input(input_file)
    reference_nodes = [nodes[n_id] for n_id in (1, 2, 3)]
    reference_coords = [(47, 30), (29, 59), (56, 35)]

    for corner, coord in find_corner_coords(nodes, reference_nodes, reference_coords):
        reference_nodes.append(corner)
        reference_coords.append(coord)

    distances = [dijkstra(nodes, n.id)[2026] for n in reference_nodes]

    candidates = possible_coords(reference_coords[0], distances[0])
    for coord, dist in zip(reference_coords[1:], distances[1:]):
        candidates &= possible_coords(coord, dist)

    assert len(candidates) == 1, "Expected exactly one result"

    return candidates.pop()



if __name__ == '__main__':
    run(part_one, part_two, FNAME)
