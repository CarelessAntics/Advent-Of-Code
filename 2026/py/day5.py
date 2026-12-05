from aoc_util import format_input, print_answers
from itertools import product

def main() -> None:
    puzzle_input = format_input("../inputs/day5.txt", format_buttons)
    print_answers(puzzle_input, p1_answer)
    #print(make_octal('9'), make_octal('123'), make_octal('173'))
    #print(execute_command('81', ("replace", '1', '9')))

def p1_answer(puzzle_in):
    button_presses: set = {0}
    command_groups = product(puzzle_in, repeat=3)
    '''appends = [x for x in puzzle_in if x[0] == 'append']
    command_groups = []
    for cmd in appends:
        for butt1, butt2 in button_perms_of_2:
            command_groups.append([cmd, butt1, butt2])
        for butt in puzzle_in:
            command_groups.append([cmd, butt])'''

    #print(command_groups)
    for command_group in command_groups:
        res = '0'
        # print(command_group)
        for command in command_group:
            res = execute_command(res, command)
        # print(res)
        button_presses.add(int(res))
    print(sorted(list(button_presses)))
    return sum(button_presses)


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