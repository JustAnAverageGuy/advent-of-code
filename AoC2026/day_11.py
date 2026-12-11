import aoc_helper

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
    instructions = list[tuple[tuple[str, int], tuple[str, int|float]]]([])
    for line in raw.splitlines():
        line = line.strip()
        if "if" in line:
            parsed = parse_instruction(line[: line.find("if")].strip())
            *_, ltgt, value = line[line.find("if") :].split()
            # print(f"'{ltgt}'")
            instructions.append(
                (
                    parsed,
                    (ltgt, int(value)),

                    # (lambda acc: acc > int(value))  if ltgt == '>' else (lambda acc: acc < int(value))
                    # lambda acc, value=value, ltgt=ltgt: (
                    #     (acc > int(value)) if ltgt == ">" else (acc < int(value))
                    # ),
                    # line[line.find("if") :]
                )
            )
            # instructions[-1][-1].__repr__ = lambda: line[line.find("if") :]
            # instructions[-1][-1].__str__ = lambda: line[line.find("if") :]
        else:
            instructions.append((parse_instruction(line), ('<', float('inf')), ))

    return instructions


data = parse_raw(raw)
print('----')

def check_cond(cond_iter):
    ltgt, value = cond_iter
    return lambda acc, value=value, ltgt=ltgt: ( (acc > value) if ltgt == ">" else (acc < value)
    )

def part_one(data=data):
    acc = 2026
    for (instr, val), cond_iter   in data:
        # print(f'{instr} {val:4} {acc:4} {cond(acc):1} : ', end="" )
        match instr:
            case 'INC':
                if check_cond(cond_iter)(acc): acc += val
            case 'FLP':
                if check_cond(cond_iter)(acc): acc = val - acc
        # print(acc)
    return acc



aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=data):
    possible_ranges = [(2026, 2026)] #inclusive ranges
    ctr = 0
    for (instr, operand), (ltgt, cutpoint)   in data[::-1]:
        new_ranges = []
        match instr:
            case 'INC':
                for (start, finish) in possible_ranges:
                    pure = list[int|float]([start, finish])
                    preimaged = list[int|float]([start - operand, finish - operand])
                    if ltgt == '>':
                        pure[1] = min(pure[1], cutpoint)
                        if pure[0] <= pure[1]: new_ranges.append(tuple(pure))
                        preimaged[0] = max(preimaged[0], cutpoint+1)
                        if preimaged[0] <= preimaged[1]: new_ranges.append(tuple(preimaged))
                    else:
                        pure[0] = max(pure[0], cutpoint)
                        if pure[0] <= pure[1]: new_ranges.append(tuple(pure))
                        preimaged[1] = min(preimaged[1], cutpoint-1)
                        if preimaged[0] <= preimaged[1]: new_ranges.append(tuple(preimaged))
            case 'FLP':
                for (start, finish) in possible_ranges:
                    pure = list[int|float]([start, finish])
                    preimaged = list[int|float]([operand-finish, operand-start])
                    if ltgt == '>':
                        pure[1] = min(pure[1], cutpoint)
                        if pure[0] <= pure[1]: new_ranges.append(tuple(pure))
                        preimaged[0] = max(preimaged[0], cutpoint+1)
                        if preimaged[0] <= preimaged[1]: new_ranges.append(tuple(preimaged))
                    else:
                        pure[0] = max(pure[0], cutpoint)
                        if pure[0] <= pure[1]: new_ranges.append(tuple(pure))
                        preimaged[1] = min(preimaged[1], cutpoint-1)
                        if preimaged[0] <= preimaged[1]: new_ranges.append(tuple(preimaged))
        # merge new_ranges
        new_ranges.sort()
        merged_new_ranges = [new_ranges[0]]
        l, r = new_ranges[0]
        for range_start, range_stop in new_ranges:
            if range_start > range_stop: continue
            if range_start <= r+1: # r+1 so that two adjacent ranges also coalesce
                r = max(range_stop, r)
                merged_new_ranges[-1] = (l, r)
            else:
                l,r = range_start, range_stop
                merged_new_ranges.append((l,r))

        possible_ranges = merged_new_ranges
        ctr += 1
        print(f'{ctr:3}', len(new_ranges))
    return sum(b-a+1 for a,b in possible_ranges)





aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=11, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=11, year=2026, solution=part_two, data=data)
