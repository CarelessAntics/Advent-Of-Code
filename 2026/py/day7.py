from aoc_util import format_input, print_answers

def format_instructions(input_raw: str):
    # instruction IDs
    # 0 - Direct location
    # 1 - Relative to another ID
    # 2 - Between 2 IDs

    lines = input_raw.split('\n')
    instructions = {line.split(" is ")[0]: line.split(" is ")[1] for line in lines}
    for n, instruction in instructions.items():
        if instruction.startswith("at "):
            instructions[n] = (0,) + tuple(int(loc) for loc in instruction.removeprefix("at ").split(','))
        elif " from " in instruction:
            offset, ref = instruction.split(" from ")
            instructions[n] = (1,) + tuple(int(x) for x in offset.split(',')) + (ref,)
        elif "between " in instruction:
            instructions[n] = (2,) + tuple(x for x in instruction.removeprefix("between ").split(" and "))
    return instructions

def main() -> None:
    puzzle_input = format_input("../inputs/day7.txt", format_instructions)
    #print(puzzle_input)
    print_answers(puzzle_input, p1_answer)

def p1_answer(puzzle_in):
    confirmed_positions = {}
    for n, instruction in puzzle_in.items():
        if instruction[0] == 0:
            confirmed_positions[n] = (instruction[1], instruction[2])
        else:
            confirmed_positions[n] = None

    #print(confirmed_positions)
    shovel_location = find_location(puzzle_in, confirmed_positions, 'SHOVEL')
    #print(confirmed_positions)

    return shovel_location

def find_location(instructions, confirmed_positions, target):
    instruction = instructions[target]
    if confirmed_positions[target] is not None:
        return confirmed_positions[target]

    match instruction[0]:
        case 0:
            return confirmed_positions[target]
        
        case 1:           
            offset = (instruction[1], instruction[2])
            offset_target = instruction[3]

            if confirmed_positions[offset_target] is None:
                offset_base_coord = find_location(instructions, confirmed_positions, offset_target)
                confirmed_positions[offset_target] = offset_base_coord
            else:
                offset_base_coord = confirmed_positions[offset_target]

            offset_position = tuple(a + b for a, b in zip(offset, offset_base_coord))
            confirmed_positions[target] = offset_position

            return offset_position
        
        case 2:
            between_target_1 = instruction[1]
            between_target_2 = instruction[2]
            # print("between targets: ", between_target_1, between_target_2)
            if confirmed_positions[between_target_1] is None:
                between_coord_1 = find_location(instructions, confirmed_positions, between_target_1)
                confirmed_positions[between_target_1] = between_coord_1
            else:
                between_coord_1 = confirmed_positions[between_target_1]

            if confirmed_positions[between_target_2] is None:
                between_coord_2 = find_location(instructions, confirmed_positions, between_target_2)
                confirmed_positions[between_target_2] = between_coord_2
            else:
                between_coord_2 = confirmed_positions[between_target_2]

            between_coord_total = tuple(b + ((a - b) // 2) for a, b in zip(between_coord_1, between_coord_2))
            confirmed_positions[target] = between_coord_total
            return between_coord_total

                

if __name__ == "__main__":
    main()