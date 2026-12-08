import aoc_helper

raw = aoc_helper.fetch(8, 2026)


def parse_raw(raw: str):
    lines = raw.splitlines()
    return [
        lines[0].split(":")[1].strip(),
        int(lines[1].split(":")[1].strip()),
        int(lines[2].split(":")[1].strip()),
    ]


data = parse_raw(raw)


def brute(seed, start, length):
    res = [*seed]
    i = 0
    while len(res) < start + length:
        res.extend(reversed(res[i : 2 * i + 1]))
        i += 1
    return "".join(res[start - 1 : start - 1 + length])


def part_one(data=data):
    return brute(*data)


aoc_helper.lazy_test(day=8, year=2026, parse=parse_raw, solution=part_one)

def wrap(func):
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        print(f'password[{args[0]}] = password[{res}]' )
        return res
    return wrapper


# @wrap
def compute_equivalent_index(target_idx, seed_len):
    while True:
        if target_idx < seed_len:
            return target_idx
        lo = -1
        hi = 10**8
        while hi - lo > 1:
            m = (lo + hi) // 2
            range_upper_bound = seed_len + m*(m+1)//2 + m
            # b  = a + m
            if range_upper_bound >= target_idx:
                hi = m
            else:
                lo = m
        i = hi
        ##
        ## thus reversed(password[i:2*i+1]) was mapped to password[ln+i*(i+1)//2, ln+(i+2)*(i+1)//2 ]
        ##
        a = seed_len + i * (i + 1) // 2
        target_idx = 2 * i + a - target_idx
    # return compute_equivalent_index(2*i + a - target_idx, seed_len)


# part_one_check
seed, start, length = "abcde", 60, 8
print(
    "".join(
        [
            seed[compute_equivalent_index(r, len(seed))]
            for r in range(start-1, start-1 + length)
        ]
    )
)


def part_two(data=data):
    seed, start, length = data

    start += 100000000000000

    return "".join(
        [
            seed[compute_equivalent_index(r, len(seed))]
            for r in range(start-1, start-1 + length)
        ]
    )

    # return brute(seed, start + 100000000000000, length)


aoc_helper.lazy_test(day=8, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=8, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=8, year=2026, solution=part_two, data=data)
