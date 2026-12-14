from collections import deque
from enum import Enum, auto
from itertools import combinations
from pprint import pprint

import aoc_helper
from aoc_helper import (
    Grid,
    PrioQueue,
    iter,
)

raw = aoc_helper.fetch(12, 2026)


Grid._Grid__repr_row = lambda self, row: "    " + " ".join(map(str, row)) + "\n"  # pyright: ignore[reportAttributeAccessIssue]


def parse_raw(raw: str):
    grids = dict[str, tuple[Grid[int], Grid[str]]]({})
    for name_line, recursive_lines, mundane_lines in iter(raw.split("\n\n")).chunk(3):
        name = name_line.strip()[6]
        recursive = Grid.from_string(recursive_lines, lambda x: x)
        mundane = Grid.from_string(mundane_lines)
        print(mundane_lines.replace("#", "⬛").replace(".", "⬜"), end="\n\n")
        grids[name] = (mundane, recursive)
    return grids


class Direction(Enum):
    LR = "LR"
    LU = "LU"
    DL = "DL"
    DU = "DU"
    RU = "RU"
    DR = "DR"

    L = "L"
    R = "R"
    U = "U"
    D = "D"

    # RL = LR
    # UL = LU
    # DL = LD
    # DU = UD
    # RU = UR
    # RD = DR


GRIDS = parse_raw(raw)

shortest_length_cache = dict[tuple[str, int], dict[Direction, float]]({})
def shortest_path_lengths(grid_name: str,  grids:dict[str, tuple[Grid[int], Grid[str]]]=GRIDS, depth=0,):
    if (grid_name, depth) in shortest_length_cache:
        return shortest_length_cache[grid_name, depth]
    mundane_grid, recursive_grid = grids[grid_name]
    if depth == 0:
        H, W = mundane_grid.height, mundane_grid.width
        # print(f'{H = }, {W = }')
        exits = {
            (0   , H//2): "L",
            ( W-1, H//2): "R",
            (W//2, 0   ): "U",
            (W//2, H -1): "D" ,
        }
        computed_costs = {c: {} for c in exits.values()}
        for coord, side in exits.items():
            qu = deque([(coord, 0)])
            seen = set()
            while qu:
                node, dist = qu.popleft()
                if node in seen: continue
                seen.add(node)
                if node in exits and exits[node] != side:
                    computed_costs[side][exits[node]] = dist + 1 # +1 to make it the cost of exiting using that exit
                for pos, val in mundane_grid.orthogonal_neighbours(*node):
                    if val == 1 or pos in seen: continue
                    qu.append((pos, dist + 1))
        result: dict[Direction, float] = {}
        for start, end in combinations('LRUD', 2):
            start, end = sorted([start, end])
            if end not in computed_costs[start]: continue
            result[Direction(start + end)] = computed_costs[start][end]
        shortest_length_cache[grid_name, depth] = result
        # pprint(result)
        # print(recursive_grid)
        # pprint(computed_costs)
        return result
    for y in range(recursive_grid.height):
        seen = set()
        qu = PrioQueue([(0, ( Direction.L,0, y ))])
        for cost, (d, nx, ny) in qu:
            for (neix, neiy),nval in recursive_grid.orthogonal_neighbours(nx, y):
                ...





def part_one(data=GRIDS):
    # print(f'{len(data) = }')
    for g in "Tt92":
        shortest_path_lengths(g, data)


aoc_helper.lazy_test(day=12, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=GRIDS): ...


aoc_helper.lazy_test(day=12, year=2026, parse=parse_raw, solution=part_two)

shortest_length_cache = {}

aoc_helper.lazy_submit(day=12, year=2026, solution=part_one, data=GRIDS)
# aoc_helper.lazy_submit(day=12, year=2026, solution=part_two, data=data)
