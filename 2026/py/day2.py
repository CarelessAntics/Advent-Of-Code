from aoc_util import format_input

def main() -> None:
    puzzle_input: str = format_input("../inputs/day2.txt", lambda x: x)
    print(p1_answer(puzzle_input))
    print(p2_answer(puzzle_input))


def p1_answer(puzzle_input) -> int:
    color_key: dict = {'r': 6,
                       'o': 1,
                       'y': 2,
                       'g': 3,
                       'b': 4,
                       'v': 5}

    distance: int = 0
    max_move: int = len(color_key)
    position: str = 'r'
    
    for nxt in puzzle_input:
        if color_key[nxt] > color_key[position]:
            distance += color_key[nxt] - color_key[position]
        elif color_key[nxt] == color_key[position]:
            distance += max_move
        else:
            distance += color_key[nxt] + (max_move - color_key[position])

        position = nxt

    return distance


def p2_answer(puzzle_input) -> int:
    color_key: dict = {'r': 6,
                       'o': 1,
                       'y': 2,
                       'g': 3,
                       'b': 4,
                       'v': 5}

    distance: int = 0
    max_move: int = len(color_key)
    position: str = 'r'

    sort_by_distance_callback = lambda x: color_key[position] + (max_move - color_key[x])
    colors_by_distance: str = sorted(puzzle_input, key=sort_by_distance_callback)

    # Pop through the sorted list one by one, and do the same operations as in the first problem
    # The longest distance will always be between the same color (distance 6), so the colors will clump together in the list
    # Therefore the list only needs sorting when the color changes
    while True:
        if not colors_by_distance:
            break

        if colors_by_distance[0] != position:
            colors_by_distance.sort(key=sort_by_distance_callback)

        nxt = colors_by_distance.pop(0)
        if color_key[nxt] > color_key[position]:
            distance += color_key[nxt] - color_key[position]
        elif color_key[nxt] == color_key[position]:
            distance += max_move
        else:
            distance += color_key[nxt] + (max_move - color_key[position])

        position = nxt

    return distance

if __name__ == "__main__":
    main()