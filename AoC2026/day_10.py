from collections import Counter, defaultdict, deque

import aoc_helper
from aoc_helper import (
    Grid,
    PrioQueue,
    SparseGrid,
    decode_text,
    extract_ints,
    extract_iranges,
    extract_ranges,
    extract_uints,
    frange,
    irange,
    iter,
    map,
    multirange,
    range,
    search,
    tail_call,
)

raw = aoc_helper.fetch(10, 2026)


def parse_raw(raw: str):
    regions=raw.split('\n\n')
    return [Grid.from_string(region, lambda char: {"#": 1, ".": 0, "S": 2, "@":3}[char]) for region in regions]



data  = parse_raw(raw)

def part_one(data=data):
    grid: Grid[int]
    ans = 1
    for grid in data:
        print('---')
        robots = grid.find_all(3)
        region_cost = 0
        for robot in robots:
            qu = deque([(robot, 0)])
            visited = set()
            while qu:
                pos, cost = qu.popleft()
                if grid.get(*pos) == 2:
                    region_cost += cost
                    print(f'costed: { cost }')
                    break
                if pos in visited: continue
                visited.add(pos)
                for neighbour, val in grid.orthogonal_neighbours(*pos):
                    if val == 1: continue
                    if neighbour in visited: continue
                    qu.append((neighbour, cost + 1))
        ans *= region_cost
    return ans

part_one()


aoc_helper.lazy_test(day=10, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    ...


aoc_helper.lazy_test(day=10, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=10, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=10, year=2026, solution=part_two, data=data)
