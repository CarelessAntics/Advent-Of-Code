from aoc_util import format_input, print_answers
from itertools import product
import sys

def main() -> None:
    puzzle_input = format_input("../inputs/day5.txt", format_buttons)
    print_answers(puzzle_input, p1_answer, p2_answer)

def p1_answer(puzzle_in):
    button_presses: set = {0}
    command_groups = product(puzzle_in, repeat=3)

    for command_group in command_groups:
        res = '0'

        for command in command_group:
            res = execute_command(res, command)

        button_presses.add(int(res))
    return sum(button_presses)

def p2_answer(puzzle_in):
    button_presses: set = {0}

    sys.setrecursionlimit(10**6) # My beloved
    button_presses_recursive(puzzle_in, button_presses)

    return sum(button_presses)

def button_presses_recursive(commands: tuple[str, ...], value_set, current_value='0') -> None:
    new_value = '0'
    for cmd in commands:
        if current_value == '0' and cmd[0] != 'append':
            continue

        new_value: str = execute_command(current_value, cmd)

        if len(new_value) > 4 or int(new_value) in value_set or new_value == '0':
            continue

        value_set.add(int(new_value))
        button_presses_recursive(commands, value_set, new_value)


def execute_command(data_in: str, cmd: tuple[str, ...]) -> str:
    data_out: str = ''

    if cmd[0] == "append":
        if data_in[-1] == '0' and len(data_in) == 1:
            data_out = cmd[1]
        else:
            data_out = data_in + cmd[1]

    if cmd[0] == "multiply":
        data_out = str(int(data_in) * int(cmd[1]))

    if cmd[0] == "divide":
        data_out = str(int(data_in) // int(cmd[1]))

    if cmd[0] == "replace":
        data_out = ''.join([cmd[2] if x == cmd[1] else x for x in data_in])

    if cmd[0] == "oct":
        data_out = make_octal(data_in)

    if cmd[0] == "bksp":
        if len(data_in) == 1:
            data_out = '0'
        else:
            data_out = data_in[:-1]

    return data_out

# Successive euclidean division from wikipedia
# https://en.wikipedia.org/wiki/Octal#Method_of_successive_Euclidean_division_by_8
def make_octal(num: str):
    if num == '0':
        return '0'

    octal_out = ''
    number = int(num)

    # Find the largest exponent
    exponent_largest = 0
    while True:
        if 8**exponent_largest > number:
            break
        exponent_largest += 1

    for exponent in range(exponent_largest - 1, -1, -1):
        octal_out += str(number // 8**exponent)
        number = number % 8**exponent

    return octal_out

# Honestly I should just do it by hand at this point
def format_buttons(raw_input: str) -> list[tuple[str, ...]]:
    buttons = [''.join(filter(lambda x: x not in '[]', butt)) for butt in raw_input.split(' ')]
    puzzle_input: list[tuple[str, ...]] = []

    # This is very funny to me
    for butt in buttons:
        if len(butt) == 1:
            puzzle_input.append(("append", butt))
            continue
        if butt[0] == '*':
            puzzle_input.append(("multiply", butt[1]))
            continue
        if butt[0] == '/':
            puzzle_input.append(("divide", butt[1]))
            continue
        if '->' in butt:
            numbers: list[str, str] = [x for x in butt.split('->')]
            puzzle_input.append(("replace", numbers[0], numbers[1]))
            continue
        if butt in ["oct", "bksp"]:
            puzzle_input.append((butt,))
            continue
        print("shouldn't be here m8")

    return puzzle_input

if __name__ == "__main__":
    main()