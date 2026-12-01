from aoc_util import format_input
import math

def main():
    puzzle_in = format_input("../inputs/day1.txt", lambda x: [int(y) for y in x.split('\n')])
    print(p1_answer(puzzle_in))
    print(p2_answer(puzzle_in))

def p1_answer(puzzle_in : list):
    ids = set(puzzle_in)
    counts = {}
    for id in ids:
        counts[id] = puzzle_in.count(id)

    counts_sorted = {k: v for k, v in sorted(counts.items(), key=lambda x: x[1])}
    return math.prod(list(reversed(counts_sorted.keys()))[:3])

def p2_answer(puzzle_in : list):
    ids = set(puzzle_in)
    counts = {}
    for id in ids:
        counts[id] = puzzle_in.count(id)

    counts_sorted = {k: v for k, v in sorted(counts.items(), key=lambda x: x[1])}
    return math.prod(list(counts_sorted.keys())[:3])

if __name__ == "__main__":
    main()