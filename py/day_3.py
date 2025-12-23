def main():
    with open("../input/day3/input.txt", 'r') as f:
        puzzle_input = f.read().splitlines()

    p1_answer = solve_p1(puzzle_input)
    p2_answer = solve_p2(puzzle_input)

    print(f"P1 Answer: {p1_answer}\nP2 Answer: {p2_answer}")

    
def solve_p1(puzzle_input):
    joltage_sum = 0
    for bank in puzzle_input:
        joltage = int(get_highest_joltage_recursive(bank, count=2))
        joltage_sum += joltage

    return joltage_sum


def solve_p2(puzzle_input):
    joltage_sum = 0
    for bank in puzzle_input:
        joltage = int(get_highest_joltage_recursive(bank, count=12))
        joltage_sum += joltage

    return joltage_sum


# Find the highest number and the first instance of it. Cut the string from the first instance to the end and then search that for the highest number
# Every recursion gets a shorter string to work with and leaves a tail at the end
def get_highest_joltage_recursive(bank : str, count: int = 12, i : int =0):
    if i >= count - 1:
        return str(max(int(x) for x in bank))
    highest : str = str(max(int(x) for x in bank[:-(count - 1 - i)]))
    index : int = bank.index(highest)
    return highest + get_highest_joltage_recursive(bank[index+1:], count=count, i= i + 1)


if __name__ == "__main__":
    main()