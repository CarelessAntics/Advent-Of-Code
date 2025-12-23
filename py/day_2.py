def main():

    with open("../input/day2/input.txt") as f:
        puzzle_input : list[tuple[int]] = [tuple(int(n) for n in id_range.split('-')) for id_range in f.read().split(',')]

    p1_ans = solve_p1(puzzle_input)
    p2_ans = solve_p2(puzzle_input)

    print(f"P1 Answer: {p1_ans}\nP2 Answer: {p2_ans}")


def solve_p1(puzzle_input):

    id_sum = 0
    for id_range in puzzle_input:
        invalids = find_double_repeats(id_range)
        id_sum += sum(invalids)

    return id_sum

def solve_p2(puzzle_input):

    id_sum = 0
    for id_range in puzzle_input:
        invalids = find_any_repeats(id_range)
        id_sum += sum(invalids)

    return id_sum


# Find invalid IDs from given number range
# Invalid ID is a number whose digits repeat TWICE e.g. 1010, 2222, 123123, 44, etc etc
def find_double_repeats(id_range : tuple[int, int]):
    # Gather repeats into a set to eliminate duplicates
    repeats = set()

    range_low = id_range[0]
    range_high = id_range[1]

    n_digits_low = len(str(range_low))
    n_digits_high = len(str(range_high))

    digits_range : list[int] = list(range(n_digits_low, n_digits_high + 1))

    for i, digits in enumerate(digits_range):
        # if the number of digits is odd, the number can't have a twice-repeating number
        if not is_even(digits):
            continue

        chunk_size = digits // 2

        is_start : bool = i == 0
        is_end : bool = i == len(digits_range) - 1

        start : int = range_low
        end : int = range_high

        # Handle the range extending over multiple digit counts
        if not is_start:
            start = int('1' + '0' * (digits - 1))
        if not is_end:
            end = int('9' * digits)

        # Divide the number into chunks
        start_chunks : list[str] = divide_string(str(start), chunk_size, return_ints=False)
        end_chunks : list[str] = divide_string(str(end), chunk_size, return_ints=False)

        chunk_count : int = len(start_chunks)

        # Take the first chunk as a first possible repeating pattern
        first_pattern : str = start_chunks[0]
        last_pattern : str = end_chunks[0]

        # Create the patterns as possible lowest and highest pattern numbers / Invalid IDs
        # 23 -> 2323
        first_candidate = int(first_pattern * chunk_count)
        last_candidate = int(last_pattern * chunk_count)

        # If either candidate is outside initial range, adjust the pattern chunk by one
        if int(first_candidate) < start:
            first_pattern = str(int(start_chunks[0]) + 1)

        if int(last_candidate) > end:
            last_pattern = str(int(end_chunks[0]) - 1)

        # If the adjustment results in the low bound ending up higher than the high bound, the initial range has no invalid ID
        if int(last_pattern * chunk_count) < int(first_pattern * chunk_count):
           continue

        current_patterns : set[int] = set(int(str(x) * chunk_count) for x in range(int(first_pattern), int(last_pattern) + 1))
        repeats.update(current_patterns)

    return repeats or {0}



# Find invalid IDs from given number range
# Invalid ID is a number whose digits repeat TWICE OR MORE e.g. 1010, 22222, 123123123123, 444, etc etc
def find_any_repeats(id_range : tuple[int, int]):
    # Gather the results into a set to eliminate duplicates
    repeats = set()

    range_low : int = id_range[0]
    range_high : int = id_range[1]

    # Count the digits of the bounds, and gather them and the ones in between into an iterable
    n_digits_low : int = len(str(range_low))
    n_digits_high : int = len(str(range_high))

    digits_range : list[int] = list(range(n_digits_low, n_digits_high + 1))

    # Look for repeats through all the possible digit amounts within the number range (e.g. 10-2380 has 3 digit amounts: [2, 3, 4])
    # I do this by dividing the number into chunks of digits (e.g. 12345678 into chunks of 2 -> [12, 34, 56, 78])
    # To have a pattern, the pattern needs to fit into the number evenly, therefore I get the factors of the digit count to have all the possible chunk sizes
    for i, digits in enumerate(digits_range):

        # Get the factors for the current digit range to get the sizes for possible chunks
        chunk_sizes = find_factors(digits)

        for chunk_size in chunk_sizes:
            # Checks to see if the current digit count contains either of the bounds
            is_start : bool = i == 0
            is_end : bool = i == len(digits_range) - 1

            start : int = range_low
            end : int = range_high

            # Handle the range extending over multiple digit counts
            if not is_start:
                start = int('1' + '0' * (digits - 1))
            if not is_end:
                end = int('9' * digits)


            start_chunks : list[str] = divide_string(str(start), chunk_size, return_ints=False)
            end_chunks : list[str] = divide_string(str(end), chunk_size, return_ints=False)

            chunk_count : int = len(start_chunks)

            # Take the first chunk as a first possible repeating pattern
            first_pattern : str = start_chunks[0]
            last_pattern : str = end_chunks[0]

            # Create the patterns as possible lowest and highest pattern numbers / Invalid IDs
            first_candidate = int(first_pattern * chunk_count)
            last_candidate = int(last_pattern * chunk_count)

            # If either candidate is outside initial range, adjust the pattern chunk by one
            if int(first_candidate) < start:
                first_pattern = str(int(start_chunks[0]) + 1)

            if int(last_candidate) > end:
                last_pattern = str(int(end_chunks[0]) - 1)

            # If the adjustment results in the low bound ending up higher than the high bound, the initial range has no invalid ID
            if int(last_pattern * chunk_count) < int(first_pattern * chunk_count):
                continue

            # print(f"first_pattern: {first_pattern}, last_pattern: {last_pattern}")
            # print(f"first_candidate = {first_candidate}, last_candidate = {last_candidate}")

            current_patterns : set[int] = set(int(str(x) * chunk_count) for x in range(int(first_pattern), int(last_pattern) + 1))
            repeats.update(current_patterns or {0})

            # print(f"start: {range_low}, end: {range_high}, chunk_size: {chunk_size}\nstart chunks: {start_chunks}\nend chunks: {end_chunks}\npatterns detected: {current_patterns}")

    return repeats or {0}

# Get all the factors of the number n, excluding itself
def find_factors(n : int):

    dividers = []

    # 2 is a special case
    if n == 2:
        dividers.append(1)

    for i in range(1, n-1):
        if n % i == 0:
            dividers.append(i)

    return tuple(dividers)

# Split string into chunks of specified size
def divide_string(in_str : str, chunk_size : int, return_ints : bool =True):

    out_list = []
    chunk_count = len(in_str) // chunk_size

    for i in range(chunk_count):
        start = i * chunk_size
        end = start + chunk_size
        chunk = in_str[start:end]

        if return_ints:
            out_list.append(int(chunk))
        else:
            out_list.append(chunk)

    return  out_list


def is_even(n : int):

    return n^1 == n+1


if __name__ == "__main__":
    main()