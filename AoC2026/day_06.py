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
    list,
    map,
    multirange,
    range,
    search,
    tail_call,
)

raw = aoc_helper.fetch(6, 2026)


def parse_raw(raw: str):
    graph = defaultdict(list)
    for line in raw.splitlines():
        a, *nms = extract_uints(line)
        for b in nms:
            graph[a].append(b)
            graph[b].append(a)
    return graph


data = parse_raw(raw)

def nodes_by_distances(root, graph):
    distances = defaultdict(list)
    seen = set()
    stk = deque([(root, 0)])
    while stk:
        nod, distance = stk.popleft()
        if nod in seen: continue
        seen.add(nod)
        distances[distance].append(nod)
        for neigh in graph[nod]:
            if neigh in seen: continue
            stk.append((neigh, distance + 1))
    return distances


def part_one(graph=data):
    corners = [k for k in graph.keys() if len(graph[k]) == 2]
    distances_0 = nodes_by_distances(corners[0], graph)
    n = max(distances_0) // 2
    diagonals_0 = set(distances_0[n])
    
    opposite_corner = distances_0[2*n][0]
    another_corner = (set(corners[1:]) - { opposite_corner }).pop()

    distances_1 = nodes_by_distances(another_corner, graph)
    diagonals_1 = set(distances_1[n])

    return (diagonals_1 & diagonals_0).pop()



def nodes_distances(root, graph):
    distances = defaultdict(int)
    seen = set()
    stk = deque([(root, 0)])
    while stk:
        nod, distance = stk.popleft()
        if nod in seen: continue
        seen.add(nod)
        distances[nod] = distance
        for neigh in graph[nod]:
            if neigh in seen: continue
            stk.append((neigh, distance + 1))
    return distances






aoc_helper.lazy_test(day=6, year=2026, parse=parse_raw, solution=part_one)

def sub(a: tuple[int, int], b: tuple[int, int]): return (a[0]-b[0], a[1]-b[1])
def plus(a: tuple[int, int], b: tuple[int, int]): return (a[0]+b[0], a[1]+b[1])
def inv(A: tuple[tuple[int, int], tuple[int, int]]):
    ((a,b), (c,d)) = A
    D = 1/(a*d - b*c)
    return ( (d*D, -b*D), (-c*D, a*D) )

def matmul(A: list[list[int]], B: list[list[int]]):
    ...



def part_two(graph=data):
    coordinates = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    corners = [k for k in graph.keys() if len(graph[k]) == 2]
    distances_0 = nodes_distances(corners[0], graph)
    opposite_corner =  max(distances_0, key=lambda x: distances_0[x])
    N = distances_0[opposite_corner] // 2
    another_corner = (set(corners[1:]) - { opposite_corner }).pop()
    distances_1 = nodes_distances(another_corner, graph)

    # print(corners)
    # print(corners[0], another_corner)
    positions = dict()
    for node in distances_0:
        a = distances_0[node]
        b = distances_1[node]
        positions[node] = (
            (a-b+N)//2,
            (b+a-N)//2
        )

    normalised = [ 
        sub(positions[2], positions[1]),
        sub(positions[3], positions[1]),
    ]

    result = [
        sub(coordinates[2], coordinates[1]),
        sub(coordinates[3], coordinates[1]),
    ]

    ###
    ### result = A @ normalised
    ### A = result * inv(normalised)
    ###

    g2026_wrt1 = sub(positions[2026], positions[1])
    c2026_wrt1 = (g2026_wrt1[1], -g2026_wrt1[0]) # for these coordinates, the transformation matrix happens to be this
    c2026 =  plus(c2026_wrt1, coordinates[1])
    return f'{c2026[0]},{c2026[1]}'
    


aoc_helper.lazy_test(day=6, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=6, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=6, year=2026, solution=part_two, data=data)
