from aoc_util import format_input

def main() -> None:
    puzzle_input: list[list[bool]] = format_input("../inputs/day3.txt", lambda x: [[ch == '#' for ch in line] for line in x.split('\n')])
    print(p1_answer(puzzle_input))


# Instead of a big grid of trees, just save their row index and compare those
def p1_answer(puzzle_in: list[list[bool]]) -> int:
    squares: int = 0
    index_table: list[list[int]] = [[i for i, x in enumerate(y) if x] for y in puzzle_in]

    for j, row in enumerate(index_table):
        if not row or j == len(index_table) - 1:
            continue

        for i, tree in enumerate(row):
            if i == len(row) - 1:
                continue

            for next_tree in row[i+1:]:
                distance_to_next: int = next_tree - tree
                try:
                    next_row = index_table[j + distance_to_next]
                except IndexError:
                    continue 

                if tree in next_row and next_tree in next_row:
                    squares += 1

    return squares

if __name__ == "__main__":
    main()