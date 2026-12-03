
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
    ans = 0
    for y1 in range(data.height):
        for x1 in range(data.width):
            if not data.get(x1, y1): continue
            for y2 in range(y1, data.height):
                for x2 in range(x1+1, data.width):
                    if not data.get(x2, y2): continue
                    if data.get(x1-y1+y2, x1-x2+y1) and data.get(x2-y1+y2, x1-x2+y2):
                        ans += 1
    return ans


aoc_helper.lazy_test(day=3, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=3, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=3, year=2026, solution=part_two, data=data)
