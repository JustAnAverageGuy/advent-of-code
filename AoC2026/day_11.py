from collections import Counter, defaultdict, deque
from operator import lt, gt
from typing import Callable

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
    list,
    map,
    multirange,
    range,
    search,
    tail_call,
)

raw = aoc_helper.fetch(11, 2026)


def parse_instruction(line):
    *_, a, b, c = line.split()
    if b == "+":
        assert a == "acc"
        return ("INC", int(c))
    else:
        assert c == "acc"
        return ("FLP", int(a))



def parse_raw(raw: str):
    instructions = list[tuple[tuple[str, int], Callable[[int], bool]]]([])
    for line in raw.splitlines():
        line = line.strip()
        if "if" in line:
            parsed = parse_instruction(line[: line.find("if")].strip())
            *_, ltgt, value = line[line.find("if") :].split()
            # print(f"'{ltgt}'")
            instructions.append(
                (
                    parsed,
                    # (lambda acc: acc > int(value))  if ltgt == '>' else (lambda acc: acc < int(value))
                    lambda acc, value=value, ltgt=ltgt: (
                        (acc > int(value)) if ltgt == ">" else (acc < int(value))
                    ),
                    # line[line.find("if") :]
                )
            )
            # instructions[-1][-1].__repr__ = lambda: line[line.find("if") :]
            # instructions[-1][-1].__str__ = lambda: line[line.find("if") :]
        else:
            instructions.append((parse_instruction(line), lambda acc: True, ))

    return instructions


data = parse_raw(raw)
print('----')


def part_one(data=data):
    acc = 2026
    for (instr, val), cond   in data:
        # print(f'{instr} {val:4} {acc:4} {cond(acc):1} : ', end="" )
        match instr:
            case 'INC':
                if cond(acc): acc += val
            case 'FLP':
                if cond(acc): acc = val - acc
        # print(acc)
    return acc



aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=data):
    possible = {2026}
    ctr = 0
    for (instr, val), cond   in data[::-1]:
        prev_possible = set()
        match instr:
            case 'INC':
                for acc in possible:
                    if cond(acc-val): prev_possible.add(acc-val)
                    if not cond(acc): prev_possible.add(acc)
            case 'FLP':
                for acc in possible:
                    if cond(val-acc): prev_possible.add(val-acc)
                    if not cond(acc): prev_possible.add(acc)
        possible = prev_possible
        ctr += 1
        print(f'{ctr:3}', len(possible))
    return len(possible)





aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=11, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=11, year=2026, solution=part_two, data=data)
