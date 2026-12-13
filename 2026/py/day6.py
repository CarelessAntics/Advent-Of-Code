from aoc_util import format_input, print_answers
import math

def puzzle_format(raw_in):
    step1 = raw_in.split('\n')
    step2 = [line.split('-') for line in step1]
    step3 = [(int(ch[0]), [int(c) for c in ch[1].split(',')]) for ch in step2]
    return step3

def main() -> None:
    puzzle_input = format_input("../inputs/test.txt", puzzle_format)
    print_answers(puzzle_input, p1_answer, p2_answer)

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

def p2_answer(puzzle_in: list[tuple[int, list[int]]]) -> int:
    targets = {1: (47, 30),
               2: (29, 59),
               3: (56, 35)}
    targets_test = {1: (11, 20),
                    2: (10, 22),
                    3: (12, 20)}
    
    targets = targets_test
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

    ordered_grid = [ordered_edges[0]]
    for y in range(len(ordered_grid[0]) - 1):
        previous_line = ordered_grid[y-1]
        current_line = ordered_grid[y]
        new_line = []

        for x in current_line:
            new_line.append([n for n in grid[x] if n not in current_line and n not in previous_line][0])
        ordered_grid.append(new_line)

    ordered_grid_dict = {}
    for y, row in enumerate(ordered_grid):
        for x, light in enumerate(row):
            ordered_grid_dict[light] = (x, y)

    found = {}
    for flip in ['x', 'y', 'both']:
        flipped = grid_flip(ordered_grid_dict, grid_side_length, flip)
        translate = tuple(a - b for a, b in zip(targets[1], flipped[1])) 
        translated = grid_translate(ordered_grid_dict, translate)
        print(translated)
        if all(coord[0] == translated[tgt][0] and coord[1] == translated[tgt][1] for tgt, coord in targets.items()):
            found = flipped
            break
        for rot in ['cw', 'ccw']:
            rotated = grid_rotate(flipped, grid_side_length, rot)
            translate = tuple(a - b for a, b in zip(targets[1], rotated[1])) 
            translated = grid_translate(ordered_grid_dict, translate)
            if all(coord[0] == translated[tgt][0] and coord[1] == translated[tgt][1] for tgt, coord in targets.items()):
                found = flipped
                break

    if found:
        print(found[7])
    else:
        print('uh oh')

    print("original")
    print(ordered_grid_dict)
    print("rotated")
    print(grid_rotate(ordered_grid_dict, grid_side_length, direction='cw'))
    print(grid_rotate(ordered_grid_dict, grid_side_length, direction='ccw'))
    print("flipped")
    print(grid_flip(ordered_grid_dict, grid_side_length, axis='x'))
    print(grid_flip(ordered_grid_dict, grid_side_length, axis='y'))
    print(grid_flip(ordered_grid_dict, grid_side_length, axis='both'))

    
'''def grid_flip(grid: list[list[int]], axis: str = 'x') -> list[list[int]]:
    axis = axis.lower()
    if axis == 'x' or axis == 'both':
        grid = [x[::-1] for x in grid]
    if axis == 'y' or axis == 'both':
        grid = grid[::-1]

    return grid

def grid_rotate(grid: list[list[int]], direction: str = 'cw') -> list[list[int]]:
    new_grid = []
    direction = direction.lower()

    if direction == 'cw':
        for x in range(len(grid[0])):
            row = []
            for y in range(len(grid) -1, -1, -1):
                row.append(grid[y][x])
            new_grid.append(row)
    elif direction == 'ccw':
        for x in range(len(grid[0]) -1, -1, -1):
            row = []
            for y in range(len(grid)):
                row.append(grid[y][x])
            new_grid.append(row)

    return new_grid'''

def grid_flip(ordered_grid: dict[int: tuple[int, int]], grid_side_length: int, axis: str = 'x') -> dict[int: tuple[int, int]]:
    grid_half = grid_side_length // 2
    new_grid = {}
    axis = axis.lower()
    for light, coord in ordered_grid.items():
        new_coord = [x - grid_half for x in coord]
        if axis in ('x', 'both'):
            new_coord[0] *= -1
        if axis in ('y', 'both'):
            new_coord[1] *= -1
        new_grid[light] = tuple(x + grid_half for x in new_coord)
    return new_grid

def grid_rotate(ordered_grid: dict[int: tuple[int, int]], grid_side_length: int, direction: str = 'cw') -> dict[int: tuple[int, int]]:
    grid_half = grid_side_length // 2
    new_grid = {}
    direction = direction.lower()
    for light, coord in ordered_grid.items():
        new_coord = [x - grid_half for x in coord]
        if direction == 'cw':
            new_coord = [new_coord[1], -new_coord[0]]
        if direction == 'ccw':
            new_coord = [-new_coord[1], new_coord[0]]
        new_grid[light] = tuple(x + grid_half for x in new_coord)
    return new_grid

def grid_translate(ordered_grid: dict[int: tuple[int, int]], amount: tuple[int, int]):
    return {k: (v[0] + amount[0], v[1] + amount[1]) for k, v in ordered_grid.items()}

def grid_print(grid) -> None:
    print('---' * len(grid[0]), sep='\t')
    for row in grid:
        print(*row, sep='\t')

    print('---' * len(grid[0]), sep='\t')


    '''print(ordered_edges)
    min_X = [t for t, c in targets.items() if c[0] == min(x[0] for x in targets.values())]
    min_Y = [t for t, c in targets.items() if c[1] == min(x[1] for x in targets.values())]
    print("minimums: ", min_X, min_Y)
    ordered_corners = []
    new_corners = []
    for target, coord in targets.items():
        if target not in corners:
            closest = find_shortest_distance(grid, target, lambda g, x: len(g[x]) == 3)
            distance_secondary = [edge.index(target) for edge in ordered_edges if target in edge]
            print(distance_secondary)
        else:

            ordered_corners.append(coord)
        print(target, closest)
        print(ordered_corners)'''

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

def find_shortest_distance(grid: dict[int: list[int]], start: int, target: callable) -> tuple[int, int]:
    neighbors = set(grid[start])
    visited = {start}
    distance = 0

    if target(grid, start):
        return (start, distance)

    while True:
        new_neighbors = set()
        visited_amount = len(visited)
        distance += 1
        for neighbor in neighbors:
            if neighbor not in visited:
                if target(grid, neighbor):
                    return (neighbor, distance)
                visited.add(neighbor)
                new_neighbors.update(set(grid[neighbor])) # if x not in visited))

        if visited_amount == len(visited):
            return (None, None)
        neighbors = new_neighbors



if __name__ == "__main__":
    main()