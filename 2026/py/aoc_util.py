# Silly little functions to reduce the amount of retyping the same stuff

def format_input(in_path : str, callback : callable) -> ...:
    with open(in_path) as f:
        input_str: str = f.read()

    return callback(input_str)

def print_answers(puzzle_input : ..., *args : list[callable]) -> None:
    for i in range(len(args)):
        print(f"Solution {i+1} is {args[i](puzzle_input)}")