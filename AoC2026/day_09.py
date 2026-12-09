from itertools import product

import aoc_helper

from aoc_helper import (
    Grid,
)

raw = aoc_helper.fetch(9, 2026)

from enum import Enum, IntFlag


class Direction(IntFlag):
    LEFT = 1
    RIGHT = 1 << 1
    UP = 1 << 2
    DOWN = 1 << 3


LEFT = Direction.LEFT
RIGHT = Direction.RIGHT
UP = Direction.UP
DOWN = Direction.DOWN


class Connection(Enum):
    NO = 0
    YES = 1
    UNKNOWN = 2


YES_CONNECTION = Connection.YES
NO_CONNECTION = Connection.NO
UNKNOWN_CONNECTION = Connection.UNKNOWN

# LEFT  = 1
# RIGHT = 1 << 1
# UP    = 1 << 2
# DOWN  = 1 << 3
#
# ALL = LEFT | RIGHT | UP | DOWN
#
# NO_CONNECTION = 0
# YES_CONNECTION = 1
# UNKNOWN_CONNECTION = 2


class Node:
    def __init__(self, char: str):
        self.char = char
        self.cons = self.is_connection_possible = {
            "LEFT": UNKNOWN_CONNECTION,
            "RIGHT": UNKNOWN_CONNECTION,
            "UP": UNKNOWN_CONNECTION,
            "DOWN": UNKNOWN_CONNECTION,
        }
        # 0: no connection
        # 1: guranteed connection
        # 2: unknown
        self.is_determined = False

        match char:
            case ".":
                self.type = LEFT | RIGHT | UP | DOWN
                self.cost = 0
            case "|":
                self.type = UP | DOWN
                self.UP = YES_CONNECTION
                self.DOWN = YES_CONNECTION
                self.LEFT = NO_CONNECTION
                self.RIGHT = NO_CONNECTION
                self.is_determined = True
                self.cost = 2
            case "-":
                self.type = LEFT | RIGHT
                self.LEFT = YES_CONNECTION
                self.RIGHT = YES_CONNECTION
                self.UP = NO_CONNECTION
                self.DOWN = NO_CONNECTION
                self.is_determined = True
                self.cost = 3
            case "F":
                self.type = RIGHT | DOWN
                self.RIGHT = YES_CONNECTION
                self.DOWN = YES_CONNECTION
                self.LEFT = NO_CONNECTION
                self.UP = NO_CONNECTION
                self.is_determined = True
                self.cost = 5
            case "7":
                self.type = LEFT | DOWN
                self.LEFT = YES_CONNECTION
                self.DOWN = YES_CONNECTION
                self.RIGHT = NO_CONNECTION
                self.UP = NO_CONNECTION
                self.is_determined = True
                self.cost = 7
            case "L":
                self.type = RIGHT | UP
                self.RIGHT = YES_CONNECTION
                self.UP = YES_CONNECTION
                self.LEFT = NO_CONNECTION
                self.DOWN = NO_CONNECTION
                self.is_determined = True
                self.cost = 11
            case "J":
                self.type = LEFT | UP
                self.LEFT = YES_CONNECTION
                self.UP = YES_CONNECTION
                self.RIGHT = NO_CONNECTION
                self.DOWN = NO_CONNECTION
                self.is_determined = True
                self.cost = 13
            case "#":
                self.type = 0
                self.LEFT = NO_CONNECTION
                self.RIGHT = NO_CONNECTION
                self.UP = NO_CONNECTION
                self.DOWN = NO_CONNECTION
                self.is_determined = True
                self.cost = 0
            case _:
                raise ValueError(f"Unknown node character: {char!r}")

    def check(self):
        directions = {
            "LEFT": Direction.LEFT,
            "RIGHT": Direction.RIGHT,
            "UP": Direction.UP,
            "DOWN": Direction.DOWN,
        }

        # A blocked node has no connections and is already determined.
        if self.char == "#":
            if any(getattr(self, name) is not Connection.NO for name in directions):
                raise ValueError("A '#' node cannot have connections")
            self.is_determined = True
            return True

        connected = [
            name for name in directions
            if getattr(self, name) is Connection.YES
        ]
        disconnected = [
            name for name in directions
            if getattr(self, name) is Connection.NO
        ]
        unknown = [
            name for name in directions
            if getattr(self, name) is Connection.UNKNOWN
        ]

        if len(connected) > 2 or len(disconnected) > 2:
            raise ValueError("A node must have exactly two connections")

        # Two YES connections mean every other direction must be NO.
        if len(connected) == 2:
            for name in unknown:
                setattr(self, name, Connection.NO)

        # Two NO connections mean every other direction must be YES.
        elif len(disconnected) == 2:
            for name in unknown:
                setattr(self, name, Connection.YES)

        else:
            return False  # Not enough information to determine the node yet.

        connected = [
            name for name in directions
            if getattr(self, name) is Connection.YES
        ]
        if len(connected) != 2:
            raise ValueError("A node must have exactly two connections")

        pipe_info = {
            frozenset(("UP", "DOWN")): ("|", 2),
            frozenset(("LEFT", "RIGHT")): ("-", 3),
            frozenset(("RIGHT", "DOWN")): ("F", 5),
            frozenset(("LEFT", "DOWN")): ("7", 7),
            frozenset(("RIGHT", "UP")): ("L", 11),
            frozenset(("LEFT", "UP")): ("J", 13),
        }

        key = frozenset(connected)
        if key not in pipe_info:
            raise ValueError(f"Invalid connection pair: {key}")

        self.type = directions[connected[0]] | directions[connected[1]]
        self.char, self.cost = pipe_info[key]
        self.is_determined = True
        return True



    # property shorthands {{{
    @property
    def UP(self):
        """The UP property."""
        return self.is_connection_possible["UP"]

    @UP.setter
    def UP(self, value):
        self.is_connection_possible["UP"] = value

    @property
    def DOWN(self):
        """The DOWN property."""
        return self.is_connection_possible["DOWN"]

    @DOWN.setter
    def DOWN(self, value):
        self.is_connection_possible["DOWN"] = value

    @property
    def LEFT(self):
        """The LEFT property."""
        return self.is_connection_possible["LEFT"]

    @LEFT.setter
    def LEFT(self, value):
        self.is_connection_possible["LEFT"] = value

    @property
    def RIGHT(self):
        """The RIGHT property."""
        return self.is_connection_possible["RIGHT"]

    @RIGHT.setter
    def RIGHT(self, value):
        self.is_connection_possible["RIGHT"] = value

    # }}}

    def __str__(self) -> str:  # {{{
        tile_chars = {
            "#": "□",  # obstruction
            ".": "·",  # damaged trace
            "|": "│",  # vertical
            "-": "─",  # horizontal
            "F": "┌",  # down + right
            "7": "┐",  # down + left
            "L": "└",  # up + right
            "J": "┘",  # up + left
        }
        return tile_chars[self.char]  # }}}

    def __repr__(self) -> str:
        return str(self)


def parse_raw(raw: str):
    return Grid.from_string(raw, lambda c: Node(c))


def print_grid(grid):
    for ro in grid:
        print("".join(map(str, ro)))


data = parse_raw(raw)

def cost_of_grid(grid):
    sm = 0
    for y, x in product(range(grid.height), range(grid.width)):
        sm += grid[y][x].cost * (1 + y + 1000*x)
    return sm



def part_one(grid=data):
    print()
    for x in range(grid.width):
        grid[0][x].UP = NO_CONNECTION
        grid[0][x].check()
        grid[grid.height - 1][x].DOWN = NO_CONNECTION
        grid[grid.height - 1][x].check()

    for y in range(grid.height):
        grid[y][0].LEFT = NO_CONNECTION
        grid[y][0].check()
        grid[y][grid.width - 1].RIGHT = NO_CONNECTION
        grid[y][grid.width - 1].check()

    while True:
        any_updates = False
        for y, x in product(range(grid.height), range(grid.width)):
            this = grid[y][x]
            if this is grid[-1][-2]:
                pass
            if (
                (neighbor := grid.get(x + 1, y))
                and this.RIGHT is UNKNOWN_CONNECTION
                and neighbor.LEFT is not UNKNOWN_CONNECTION
            ):
                any_updates = True
                this.RIGHT = neighbor.LEFT
                this.check()
            if (
                (neighbor := grid.get(x-1, y))
                and this.LEFT is UNKNOWN_CONNECTION
                and neighbor.RIGHT is not UNKNOWN_CONNECTION
            ):
                any_updates = True
                this.LEFT = neighbor.RIGHT
                this.check()
            if (
                (neighbor := grid.get(x, y+1))
                and this.DOWN is UNKNOWN_CONNECTION
                and neighbor.UP is not UNKNOWN_CONNECTION
            ):
                any_updates = True
                this.DOWN = neighbor.UP
                this.check()
            if (
                (neighbor := grid.get(x, y-1))
                and this.UP is UNKNOWN_CONNECTION
                and neighbor.DOWN is not UNKNOWN_CONNECTION
            ):
                any_updates = True
                this.UP = neighbor.DOWN
                this.check()
        if not any_updates: break
    return cost_of_grid(grid)

part_one()

print_grid(data)

aoc_helper.lazy_test(day=9, year=2026, parse=parse_raw, solution=part_one)


def part_two(data=data): ...


aoc_helper.lazy_test(day=9, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=9, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=9, year=2026, solution=part_two, data=data)

# vim:fdm=marker:
