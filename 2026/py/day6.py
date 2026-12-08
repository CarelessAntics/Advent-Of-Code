from aoc_util import format_input, print_answers
import math

def puzzle_format(raw_in):
    step1 = raw_in.split('\n')
    step2 = [line.split('-') for line in step1]
    step3 = [(int(ch[0]), [int(c) for c in ch[1].split(',')]) for ch in step2]
    return step3

def main() -> None:
    puzzle_input = format_input("../inputs/day6.txt", puzzle_format)
    print_answers(puzzle_input, p1_answer)

def p1_answer(puzzle_in: list[tuple[int, list[int]]]) -> int:
    grid = {}

    for light, connections in puzzle_in:
        for con in connections:
            if light not in grid.keys(): 
                grid[light] = connections
            elif con not in grid[light]:
                grid[light].append(con)

            if con not in grid.keys():
                grid[con] = [light]
            elif light not in grid[con]: 
                grid[con].append(light)

    # Assignment defines the grid as a square
    grid_side_length = int(math.sqrt(len(grid.keys())))

    # Get corner and edge vertices based on the amount of connected vertices
    corners = [x for x, y in grid.items() if len(y) == 2]
    all_edges = [x for x, y in grid.items() if len(y) == 3]
    ordered_edges = []

    # Build the edges to find the midpoint IDs
    for crn in corners:
        for direction in grid[crn]:
            edge = []
            current = direction
            edge.append(crn)
            edge.append(current)

            # -2 because we're skipping 2 positions with previous steps 
            for i in range(grid_side_length - 2):
                current = [x for x in grid[current] if (x in all_edges or x in corners) and x not in edge][0]
                edge.append(current)
            ordered_edges.append(edge)

    midpoints = set([x[grid_side_length // 2] for x in ordered_edges])

    # Starting from each midpoint, traverse the grid with Dijkstra's algorithm until halfway point, and return the last points reached
    # Intersections of those sets gives us the middle point of the grid
    searches = []
    for midpoint in midpoints:
        searches.append(search_radius_iterative(grid, midpoint, grid_side_length // 2 - 1))

    return set.intersection(*searches).pop()


def search_radius_iterative(grid: dict[int: list[int]], start: int, distance: int) -> set[int]:
    neighbors = set(grid[start])
    visited = {start}

    for dist in range(distance):
        new_neighbors = set()
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                new_neighbors.update(set(grid[neighbor])) # if x not in visited))

        neighbors = new_neighbors

    return neighbors


if __name__ == "__main__":
    main()