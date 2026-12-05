import re
import aoc_helper

raw = aoc_helper.fetch(5, 2026)


def action(button: str):
    if button      == "[bksp]" : return lambda n : n // 10
    if button      == "[oct]"  : return lambda n :        int(oct(n)[2:])
    if button[1]   == '*'      : return lambda n : n *    int(button[2])
    if button[1]   == '/'      : return lambda n : n //   int(button[2])
    if len(button) == 3        : return lambda n : 10*n + int(button[1])
    a = button[1]
    b = button[4]
    return lambda n: int(str(n).replace(a, b))

def salesman_free_action(action):
    def wrapper(n):
        res = action(n)
        if res > 9999:
            return n
        else: 
            return res
    return wrapper

def parse_raw(raw: str):
    buttons = re.findall(r'\[.*?\]', raw)
    return [salesman_free_action(action(button)) for button in buttons]

data = parse_raw(raw)

def part_one(data=data):
    reachable = set()
    stk = [(0, 0)]
    while stk:
        cur, steps = stk.pop()
        reachable.add(cur)
        for button in data:
            if steps == 2:
                reachable.add(button(cur))
            else:
                stk.append((button(cur), steps + 1))
    return sum(reachable)


aoc_helper.lazy_test(day=5, year=2026, parse=parse_raw, solution=part_one)

def part_two(data=data):
    reachable = set()
    stk = [0]
    while stk:
        cur = stk.pop()
        if cur in reachable: continue
        reachable.add(cur)
        for button in data:
            res = button(cur)
            if res in reachable: continue
            stk.append(res)
    return sum(reachable)




aoc_helper.lazy_test(day=5, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=5, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=5, year=2026, solution=part_two, data=data)
