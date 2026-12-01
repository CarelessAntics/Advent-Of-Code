def main() -> None:
    with open("../input/day6/input.txt", 'r') as f:
        puzzle_unprocessed = [x for x in f.read().splitlines()]

    whitespace = {}

    # Count whitespace in the raw input into a histogram with index as key
    for y, row in enumerate(puzzle_unprocessed):
        for x, col in enumerate(row):
            if col == ' ':
                try:
                    whitespace[x] += 1
                except KeyError:
                    whitespace[x] = 1

    # Find the keys (indices) where the whitespace amount corresponds to the length of the initial list, marking a divider column
    divider_indices = [key for key, value in whitespace.items() if value == len(puzzle_unprocessed)]
    puzzle_input = []

    # Split the lines based on the divider indices
    for line in puzzle_unprocessed:
        line_split = []
        start = 0

        for end in divider_indices:
            line_split.append(line[start:end])
            start = end + 1

        # Handle last column and    
        line_split.append(line[start:])
        puzzle_input.append(line_split)

    p1_input = rotate_2d_list(puzzle_input)
    p2_input = to_cephalopod(puzzle_input)

    p1_answer = solve_math(p1_input)
    p2_answer = solve_math(p2_input)

    print(f"P1 Answer: {p1_answer}\nP2 Answer: {p2_answer}")


# Works for both answers. Only difference is how the input is composed
def solve_math(puzzle_input : list[list]) -> int:
    count = 0
    for j, col in enumerate(puzzle_input):
        result : int
        for i, num in enumerate(col[:-1]):
            if i == 0:
                result = int(num)
                continue

            if puzzle_input[j][-1].strip() == '*':
                result *= int(num)
            else:
                result += int(num)
        # print(result)
        count += result

    return count


# Turn rows to columns and vice versa. Relies on sublists being all the same length
def rotate_2d_list(input_list_2d : list[list]) -> list[list]:
    list_rotated = []
    
    for col in range(len(input_list_2d[0])):
        line_temp = []
        for row in range(len(input_list_2d)):
            line_temp.append(input_list_2d[row][col])
        list_rotated.append(line_temp)

    return list_rotated


# Rotates the input, then rotates it again one level deeper
def to_cephalopod(input_list_2d : list[list])-> list[list]:
    list_cephalopod = []
    rotated_list = rotate_2d_list(input_list_2d)

    for col in range(len(rotated_list)):
        new_col = []

        for num in reversed(range(len(rotated_list[col][0]))):
            new_num = ''

            # -1 to ignore operators at the end
            for row in range(len(rotated_list[col])-1):
                new_num += rotated_list[col][row][num]

            new_col.append(new_num)
        # Add the operators to the end
        new_col.append(rotated_list[col][-1])
        list_cephalopod.append(new_col)

    return list_cephalopod


if __name__ == "__main__":
    main()