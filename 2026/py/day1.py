from aoc_util import format_input
import math

def main() -> None:
    puzzle_in: list[int] = format_input("../inputs/day1.txt", lambda x: [int(y) for y in x.split('\n')])
    print(p1_answer(puzzle_in))
    print(p2_answer(puzzle_in))

def p1_answer(puzzle_in : list[int]) -> int:
    ids: set = set(puzzle_in)
    counts: dict = {}
    for id in ids:
        counts[id] = puzzle_in.count(id)

    counts_sorted: list[int] = [key[0] for key in sorted(counts.items(), key=lambda x: x[1])]
    return math.prod(counts_sorted[-3:])

def p2_answer(puzzle_in : list[int]) -> int:
    ids: set = set(puzzle_in)
    counts: dict = {}
    for id in ids:
        counts[id] = puzzle_in.count(id)

    counts_sorted: list[int] = [key[0] for key in sorted(counts.items(), key=lambda x: x[1])]
    return math.prod(counts_sorted[:3])

if __name__ == "__main__":
    main()