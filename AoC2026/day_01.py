from collections import Counter
from math import prod

import aoc_helper

raw = aoc_helper.fetch(1, 2026)


def parse_raw(raw: str):
    return [*map(int, raw.splitlines())]


data = parse_raw(raw)


def part_one(data=data):
    return prod(i[0] for i in Counter(data).most_common(3))




aoc_helper.lazy_test(day=1, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=data):
    return prod([i[1] for i in sorted([(count, element) for element, count in Counter(data).items()])[:3]])


aoc_helper.lazy_test(day=1, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=1, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=1, year=2026, solution=part_two, data=data)
