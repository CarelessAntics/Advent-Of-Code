from dataclasses import dataclass

OFFSETS = ((-1, -1), (0, -1), (1, -1),
           (-1, 0),           (1, 0),
           (-1, 1), (0, 1), (1, 1))


@dataclass
class Cell:
    is_paper : bool
    neighbors : int

    def __init__(self, is_paper : bool):
        self.is_paper = is_paper
        self.neighbors = 0


def main():
    with open("../input/day4/input.txt", 'r') as f:
        puzzle_input = [list(x) for x in f.read().splitlines()]

    p1_answer = solve_p1(puzzle_input)
    p2_answer = solve_p2(puzzle_input)

    print(f"P1 Answer: {p1_answer}\nP2 Answer: {p2_answer}")


def solve_p1(puzzle_input) -> int:
    grid = get_cells(puzzle_input)
    grid = update_neighbors(grid)

    return count_accessibles(grid)


# Run the p1 solution until it returns 0
def solve_p2(puzzle_input) -> int:
    grid = get_cells(puzzle_input)
    grid = update_neighbors(grid)
    count = 0
    while True:
        current_count = count_accessibles(grid)
        if current_count == 0:
            break
        count += current_count
        grid = update_neighbors(grid)

    return count


# Take the puzzle input and turn it into a dictionary where key is the coordinate and value is a Cell dataclass
def get_cells(grid : list[list[str]]) -> dict[tuple[int, int]:Cell]:
    new_grid = {}
    for y, row in enumerate(grid):
        for x, col in enumerate(row):
            new_grid[(x, y)] = Cell(col == '@')
    return new_grid


# Update the neighbor values in the grid
def update_neighbors(grid : dict) -> dict:
    for coord, cell in grid.items():
        if not cell.is_paper:
            continue

        cell.neighbors = 0

        # Offset the coordinate by 1 into each of the 8 grid directions
        # Then check for the cell's paper value and if true, increment current cell neighbor count by 1
        for offset in OFFSETS:
            offset_coord = tuple(x[0] + x[1] for x in zip(offset, coord))
            try:
                if grid[offset_coord].is_paper:
                    cell.neighbors += 1
            except KeyError:
                continue
    return grid


# Count how many paper rolls are accessible in the current grid
# In addition, flip each accessible cell to False for the next iteration in part 2
def count_accessibles(grid : dict) -> int:
    count = 0
    for coord, cell in grid.items():
        if cell.is_paper and cell.neighbors < 4:
            count += 1
            cell.is_paper = False
    return count
        

if __name__ == "__main__":
    main()