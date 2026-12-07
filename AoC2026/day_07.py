from collections import defaultdict
from functools import cache
import sys
# sys.setrecursionlimit(10000)

import aoc_helper
from aoc_helper import ( extract_ints,)

raw = aoc_helper.fetch(7, 2026)


def parse_raw(raw: str):
    instructions = defaultdict(list)
    for line in raw.splitlines():
        if "at" in line:
            name, *_, pos = line.split()
            posi = tuple(map(int, pos.split(',')))
            instructions[name].append(('AT', posi))
            # instructions.append(('AT', name, posi))
            continue
        if "from" in line:
            other, *content, center = line.split()
            instructions[other].append(('OFFSET', tuple(extract_ints(content[1])), center))
            instructions[center].append(('OFFSET', tuple(map(lambda x: -x, extract_ints(content[1]))), other))
            # instructions.append( ())
            continue
        if "between" in line:
            name, _,_, endpoint ,_,  other = line.split()
            instructions[name].append(('MIDPOINT', endpoint, other))
            instructions[other].append(('OFFCENTER', name, endpoint)) # 2*name-endpoint
            instructions[endpoint].append(('OFFCENTER', name, other)) # 2*name-other
            # instructions.append( ())
            continue
    return instructions


data = parse_raw(raw)

def handle_instruction(type):
    if type == "at":
        return lambda position: position
    if type == "from":
        return lambda offset: lambda otherpos: (otherpos[0]+offset[0], otherpos[1]+offset[1])
    if type == "between":
        return lambda pos1: lambda pos2: ((pos1[0]+pos2[0])//2,(pos1[1]+pos2[1])//2)


def find(target, cant_haves: set)-> tuple[int, int] | None:
    # print(f'finding {target}')
    for instruction in data[target]:
        match instruction:
            case ('AT', posi):
                return posi
            case ('OFFSET', otherpos, reference):
                if reference in cant_haves: continue
                res = find(reference, cant_haves | {target})
                if res is not None:
                    x,y = res
                    return (otherpos[0]+x, otherpos[1]+y)
            case ('MIDPOINT', a, b):
                if a in cant_haves or b in cant_haves: continue
                resa = find(a, cant_haves | {target})
                resb = find(b, cant_haves | {target})
                if resa and resb:
                    ax,ay = resa
                    bx,by = resb
                    return (ax+bx)//2,(ay+by)//2
            case ('OFFCENTER', a, b):
                if a in cant_haves or b in cant_haves: continue
                resa = find(a, cant_haves | {target})
                resb = find(b, cant_haves | {target})
                if resa and resb:
                    ax,ay = resa
                    bx,by = resb
                    return (2*ax-bx),(2*ay-by)



def part_one(data=data):
    return ','.join(map(str, find('SHOVEL')))




aoc_helper.lazy_test(day=7, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    return ','.join(map(str, find('WFFG', set())))


# aoc_helper.lazy_test(day=7, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=7, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=7, year=2026, solution=part_two, data=data)
