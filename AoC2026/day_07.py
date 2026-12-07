from collections import defaultdict
from functools import cache

import aoc_helper
from aoc_helper import ( extract_ints,)

import z3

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
            # instructions[center]
            instructions[center].append(('OFFSET', tuple(map(lambda x: -x, extract_ints(content[1]))), other))
            # instructions.append( ())
            continue
        if "between" in line:
            name, _,_, endpoint ,_,  other = line.split()
            instructions[name].append(('MIDPOINT', endpoint, other))
            # instructions[other]
            # instructions[endpoint]
            instructions[other].append(('OFFCENTER', name, endpoint)) # 2*name-endpoint
            instructions[endpoint].append(('OFFCENTER', name, other)) # 2*name-other
            # instructions.append( ())
            continue
    return instructions


data = parse_raw(raw)

# def handle_instruction(type):
#     if type == "at":
#         return lambda position: position
#     if type == "from":
#         return lambda offset: lambda otherpos: (otherpos[0]+offset[0], otherpos[1]+offset[1])
#     if type == "between":
#         return lambda pos1: lambda pos2: ((pos1[0]+pos2[0])//2,(pos1[1]+pos2[1])//2)

def wrap(func):
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        print(f'[{args[0]:7}]->{res}')
        return res
    return wrapper


@wrap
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



# def part_one(data=data):
#     return ','.join(map(str, find('SHOVEL')))




# aoc_helper.lazy_test(day=7, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=data):
    solver = z3.Solver()
    variables = { k: (z3.Real(f'{k}_x'),z3.Real(f'{k}_y')) for k in data }
    for k, instructions in data.items():
        for instruction in instructions:
            match instruction:
                case ('AT', posi):
                    x,y = posi
                    solver.add( variables[k][0] == x, variables[k][1] == y)
                case ('OFFSET', otherpos, reference):
                    x,y = variables[reference]
                    solver.add(variables[k][0] == otherpos[0]+x,variables[k][1] ==  otherpos[1]+y)
                case ('MIDPOINT', a, b):
                    ax,ay = variables[a]
                    bx,by = variables[b]
                    solver.add( 2*variables[k][0] == (ax+bx),2*variables[k][1] == (ay+by))
                # case _:
                    # assert False
                case ('OFFCENTER', a, b):
                    ax,ay = variables[a]
                    bx,by = variables[b]
                    solver.add( variables[k][0] == (2*ax-bx),variables[k][1] == (2*ay-by))
    assert solver.check() == z3.sat, 'Solver failed :cri:'
    m = solver.model()
    result = m.eval(variables['X'][0]), m.eval(variables['X'][1])
    # print(result)
    return ",".join(map(str, result))


# solution attempt {{{
# def part_two(data=data):
#     return ','.join(map(str, find('X', set())))
#     known = {}
#     for target in data:
#         for instruction in data[target]:
#             if instruction[0] == 'AT':
#                 known[target] = instruction[1]
#                 break
#     c = 0
#     while 'X' not in known:
#         new = {}
#         for k in known:
#             for instr in data[k]:
#                 match instr:
#                     case ('OFFSET', offset, reference):
#                         if reference in known: continue
#                         x,y = known[k]
#                         new[reference] = (x-offset[0], y-offset[1])
#                     case ('MIDPOINT', a, b):
#                         if a in known and b in known: continue
#                         if a not in known and b not in known: continue
#                         if b in known:
#                             a,b = b,a
#                         # b = 2*k - a
#                         ax, ay = known[a]
#                         x,y = known[k]
#                         new[b] = (2*x-ax, 2*y-ay)
#                     case ('OFFCENTER', a, b):
#                         if a in known and b in known: continue
#                         if a not in known and b not in known: continue
#                         if a in known:
#                             ax, ay = known[a]
#                             x,y = known[k]
#                             new[b] = (2*ax-x, 2*ay-y)
#                         else:
#                             assert b in known
#                             bx, by = known[b]
#                             x,y = known[k]
#                             new[a] = ((bx+x)//2, (by+y)//2)
#         if not new: assert False, 'WTFFFF'
#         known.update(new)
#         c += 1
#         print(c, new)
#     print(known['X'])
# }}}





# aoc_helper.lazy_test(day=7, year=2026, parse=parse_raw, solution=part_two)

# aoc_helper.lazy_submit(day=7, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=7, year=2026, solution=part_two, data=data)

# vim:fdm=marker:
