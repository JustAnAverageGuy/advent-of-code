from itertools import chain

import aoc_helper

raw = aoc_helper.fetch(4, 2026)


def parse_raw(raw: str):
    masks = { c: (1<<i) for c, i in  zip("roygbv", range(6))}
    masks['?'] = 2**6 - 1
    return [[masks[color] for color in barcode] for barcode in raw.splitlines()]


data = parse_raw(raw)

def check(barcode: list[int], ln: int) -> bool:
    possible = [2**6-1]*ln
    for i, c in enumerate(barcode):
        possible[i % ln] &= c
        if possible[i%ln] == 0: return False
    return True

def find_min_instr(barcode: list[int]) -> int:
    if len(set(barcode)) == 1: return 1
    for ln in range(1, len(barcode)):
        if check(barcode, ln):
            return ln
    return len(barcode)

def part_one(data=data):
    ans = 0
    for barcode in data:
        ans += find_min_instr(barcode)
    return ans


aoc_helper.lazy_test(day=4, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    barcode = [*chain(*data)]
    return find_min_instr(barcode)


aoc_helper.lazy_test(day=4, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=4, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=4, year=2026, solution=part_two, data=data)
