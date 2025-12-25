def main() -> None:
    with open("../input/day5/input.txt", 'r') as f:
        puzzle_input = [section.splitlines() for section in f.read().split('\n\n')] # Divide the raw input into 2
        puzzle_ranges = [(int(y[0]), int(y[1])) for y in [x.split('-') for x in puzzle_input[0]]]
        puzzle_inputs = [int(x) for x in puzzle_input[1]]

    p1_answer = solve_p1(puzzle_ranges, puzzle_inputs)
    p2_answer = solve_p2(puzzle_ranges)

    print(f"P1 Answer: {p1_answer}\nP2 Answer: {p2_answer}")


def solve_p1(ranges : list[tuple[int, int]], numbers : list[int]) -> int:
    count = 0
    for num in numbers:
        if any(lower <= num <= upper for (lower, upper) in ranges):
            count += 1

    return count


def solve_p2(ranges : list[tuple[int, int]]) -> int:
    count = 0
    merged = merge_ranges(ranges)
    for r in merged:
        count += r[1]-r[0] + 1

    return count


# Merge ranges to remove overlaps
# Performs multiple recursive passes until no more changes are made
def merge_ranges(ranges : list[tuple[int, int]]) -> list:
    sorted_ranges : list = sorted(ranges, key= lambda x : x[0])
    merged : list = []

    # Flags for new pass and skip one loop
    changed : bool = False
    skip : bool = False

    for i in range(len(sorted_ranges)):
        if skip:
            skip = False
            continue

        try:
            # If next range's low bound is lower than current range's high bound, set new low bound to current low and next high
            if sorted_ranges[i+1][0] <= sorted_ranges[i][1]:
                changed = True
                lower : int = sorted_ranges[i][0]
                upper : int = sorted_ranges[i+1][1]

                # Furthermore, if next range's high bound is lower than current range's high bound, just use the current range
                if sorted_ranges[i+1][1] <= sorted_ranges[i][1]:
                    upper = sorted_ranges[i][1]

                # Add the result to new list and raise flag to skip next loop    
                merged.append((lower, upper))
                skip = True

            else:
                merged.append(sorted_ranges[i])
        
        # Last iteration reached
        except IndexError:
            merged.append(sorted_ranges[i])
            break

    # If merges have been performed, repeat the process to eliminate any new or missed overlaps
    if changed:
        merged = merge_ranges(merged)

    return merged


if __name__ == "__main__":
    main()