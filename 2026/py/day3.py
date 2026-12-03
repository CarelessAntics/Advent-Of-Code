from aoc_util import format_input

def main() -> None:
    puzzle_input: list[list[bool]] = format_input("../inputs/day3.txt", lambda x: [[ch == '#' for ch in line] for line in x.split('\n')])
    print(p1_answer(puzzle_input))
    print(p2_answer(puzzle_input))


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
                side_length: int = next_tree - tree
                try:
                    next_row = index_table[j + side_length]
                except IndexError:
                    continue 

                if tree in next_row and next_tree in next_row:
                    squares += 1

    return squares


# Rotation in this case = each corner is offset by the same amount in a clockwise direction
# We use a table of indices like in the last problem, but instead of just finding the next corner on the same row, we begin offsetting rows downwards from the initial corner
# From there we calculate the remaining 2 corners of the square, and see if they exist in the index table. If they do, it's a square!
def p2_answer(puzzle_in: list[list[bool]]) -> int:
    squares: int = 0
    biggest_dimension: int = max(len(puzzle_in), len(puzzle_in[0]))
    index_table: list[list[int]] = [[i for i, x in enumerate(y) if x] for y in puzzle_in]

    for j, row in enumerate(index_table):
        if not row or j == len(index_table) - 1:
            continue

        for corner_1_x in row:
            corner_1: tuple[int, int] = (corner_1_x, j)
            max_offset = biggest_dimension - min(corner_1[0], corner_1[1])

            for offset in range(max_offset):
                try:
                    search_row: list[int] = index_table[corner_1[1] + offset]
                except IndexError:
                    continue
                if not search_row:
                    continue

                # *Laughs in O(n^4)*
                for corner_2_x in search_row:
                    corner_2 = (corner_2_x, corner_1[1] + offset)
                    if (corner_2[0] == corner_1[0] and offset == 0) or corner_2[0] <= corner_1[0]:
                        continue
                    side_length: int = (corner_2[0] - corner_1[0]) + offset
                    corner_3: tuple[int, int] = (corner_1[0] + side_length - offset * 2, corner_1[1] + side_length)
                    corner_4: tuple[int, int] = (corner_1[0] - offset, corner_1[1] + side_length - offset)
                    try:
                        if corner_3[0] in index_table[corner_3[1]] and corner_4[0] in index_table[corner_4[1]]:
                            squares += 1
                    except IndexError:
                        continue 
    return squares

if __name__ == "__main__":
    main()