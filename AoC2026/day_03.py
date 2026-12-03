from itertools import combinations

import aoc_helper
from aoc_helper import (
    Grid,
    SparseGrid,
)

raw = aoc_helper.fetch(3, 2026)


def parse_raw(raw: str):
    return Grid.from_string(raw)


data = parse_raw(raw)

print("number of trees = ", sum(sum(ro) for ro in data.data))

def part_one(data=data):
    ans = 0
    for y1 in range(data.height):
        for x1 in range(data.width):
            if not data.get(x1, y1): continue
            for x2 in range(x1+1, data.width):
                if not data.get(x2, y1): continue
                side_len = x2 - x1
                if data.get(x1, y1 + side_len) and data.get(x2, y1 + side_len):
                    ans += 1
    return ans



aoc_helper.lazy_test(day=3, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    # yeah, not using the parsed grid and is reparsing the grid to get where all the trees are
    grid = set(SparseGrid.from_string(raw, int).keys())
    ans = 0
    for (x1,y1), (x2, y2) in combinations(grid, 2):
        if x1 == x2: continue
        if x1 > x2: x1, y1, x2, y2 = x2, y2, x1, y1
        if y2 < y1: continue
        ans += (x1-y1+y2, x1-x2+y1) in grid and (x2-y1+y2, x1-x2+y2) in grid
    return ans


aoc_helper.lazy_test(day=3, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=3, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=3, year=2026, solution=part_two, data=data)
