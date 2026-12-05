# Silly little functions to reduce the amount of retyping the same stuff

def format_input(in_path : str, callback : callable) -> ...:
    with open(in_path) as f:
        input_str: str = f.read()

    return callback(input_str)

def print_answers(puzzle_input : ..., p1_func : callable, p2_func : callable = None) -> None:
    print(f"Solution 1 is {p1_func(puzzle_input)}")
    if p2_func is not None:
        print(f"Solution 2 is {p2_func(puzzle_input)}")