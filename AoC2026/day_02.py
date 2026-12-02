from collections import Counter
from functools import reduce

import aoc_helper

raw = aoc_helper.fetch(2, 2026)


def parse_raw(raw: str):
    d = dict(zip("roygbv", range(6)))
    return [d[c] for c in raw.strip()]


data = parse_raw(raw)

def get_next_step(cur, target):
    return (target - cur - 1 ) % 6 + 1


def part_one(program=data):
    return reduce(lambda cur, target: cur + (target - cur - 1)%6 + 1, program, 0)
    # cur = 0
    # for target_color in program:
    #     cur += get_next_step(cur, target_color)
    # return cur


aoc_helper.lazy_test(day=2, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    cnts = Counter(data)
    optimal = []
    for i in range(6,0,-1):
        optimal.extend( [i] * cnts[i%6] )
    # equivalently
    # optimal = cnts[0]*[0]+cnts[5]*[5]+cnts[4]*[4]+cnts[3]*[3]+cnts[2]*[2]+cnts[1]*[1]
    return part_one(optimal)


aoc_helper.lazy_test(day=2, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=2, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=2, year=2026, solution=part_two, data=data)
