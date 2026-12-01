# AOC 2025 day 1 solutions

def main():
    
    with open("../input/day1/input.txt") as f:
        puzzle_input : list[tuple[str, int]] = [(line[0], int(line[1:])) for line in f.read().splitlines()]

    #print(puzzle_input)

    p1_ans : int = solve_p1(puzzle_input)
    p2_ans : int = solve_p2(puzzle_input)

    print(f"p1_answer: {p1_ans}\np2_answer: {p2_ans}")


def solve_p1(puzzle_input : list[tuple[str, int]]):

    dial : int = 50
    zero_count : int = 0

    for direction, amount in puzzle_input:
        # print(f"direction: {direction}, amount: {amount}")
        if direction == "L":
            amount *= -1
        dial = (dial + amount) % 100

        if dial == 0:
            zero_count += 1

    return zero_count


def solve_p2(puzzle_input : list[tuple[str, int]]):

    dial : int = 50
    zero_count : int = 0

    for direction, amount in puzzle_input:
        # print(f"direction: {direction}, amount: {amount}")

        # rotation count might be over 100. For every full rotation you'll get one hit
        if amount >= 100:
            full_rotations = amount // 100
            zero_count += full_rotations
            amount -= full_rotations * 100

        if direction == "L":
            amount *= -1
            if dial == 0:
                dial = 100

        dial += amount

        # Count the times the dial passes 0
        if dial <= 0 or dial > 99:
            zero_count += 1
            dial = dial % 100
        
    return zero_count


if __name__ == "__main__":
    main()