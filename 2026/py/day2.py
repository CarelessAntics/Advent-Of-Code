from aoc_util import format_input

def main() -> None:
    puzzle_input: str = format_input("../inputs/test.txt", lambda x: x)
    print(p1_answer(puzzle_input))

def p1_answer(puzzle_input) -> int:
    color_key: dict = {'r': 0,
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

if __name__ == "__main__":
    main()