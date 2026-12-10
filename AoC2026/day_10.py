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
    regions = raw.split("\n\n")
    return [
        Grid.from_string(region, lambda char: {"#": 1, ".": 0, "S": 2, "@": 3}[char])
        for region in regions
    ]


data = parse_raw(raw)


def part_one(data=data):
    grid: Grid[int]
    ans = 1
    for grid in data:
        print("---")
        robots = grid.find_all(3)
        region_cost = 0
        for robot in robots:
            qu = deque([(robot, 0)])
            visited = set()
            while qu:
                pos, cost = qu.popleft()
                if grid.get(*pos) == 2:
                    region_cost += cost
                    print(f"costed: {cost}")
                    break
                if pos in visited:
                    continue
                visited.add(pos)
                for neighbour, val in grid.orthogonal_neighbours(*pos):
                    if val == 1:
                        continue
                    if neighbour in visited:
                        continue
                    qu.append((neighbour, cost + 1))
        ans *= region_cost
    return ans


aoc_helper.lazy_test(day=10, year=2026, parse=parse_raw, solution=part_one)

# other = raw
# for k, v in dict(zip(".#S@", "⬛⬜⭐🤖")).items():
#     other = other.replace(k, v)
# print(other)


def heuristic(robots, shelters):
    # assuming robots and shelters are sorted, and hence they correspond directly
    return sum(
        abs(bx - ax) + abs(by - ay) for (ax, ay), (bx, by) in zip(robots, shelters, strict=True)
    )


def part_two(data=data):
    grid: Grid[int]
    ans = 1
    for grid in data:
        robots = tuple(sorted(grid.find_all(3)))
        shelters = tuple(sorted(grid.find_all(2)))
        # min_cost = defaultdict(lambda: float("inf"))
        min_cost: dict[tuple[tuple[int,int], ...], int] = {}
        min_cost[robots] = 0
        pq = PrioQueue([(0, robots)])
        for _, robot_positions in pq:
            if robot_positions == shelters:
                print(f'min cost for grid: {min_cost[robot_positions]}', flush=True)
                ans *= min_cost[robot_positions]
                break
            for dx, dy in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                new_positions = tuple(
                    (rx, ry)
                    if grid.get(rx + dx, ry + dy, 1) == 1
                    else (rx + dx, ry + dy)
                    for rx, ry in robot_positions
                )
                new_cost = min_cost[robot_positions] + 1
                if new_positions not in min_cost or new_cost <= min_cost[new_positions]:
                    min_cost[new_positions] = new_cost
                    priority = new_cost + heuristic(new_positions, shelters)
                    pq.push( (priority,   new_positions) )

    return ans


aoc_helper.lazy_test(day=8, year=2026, parse=parse_raw, solution=part_two)

# aoc_helper.lazy_submit(day=10, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=10, year=2026, solution=part_two, data=data)
