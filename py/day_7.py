def main() -> None:
    with open("../input/day7/input.txt", 'r') as f:
        puzzle_raw = f.read().splitlines()
        splitters = []
        start = None

        for y, row in enumerate(puzzle_raw):
            new_row = set()

            for x, col in enumerate(row):
                if col != '.':
                    if col == 'S':
                        start = x
                    else:
                        new_row.add(x)

            if not new_row:
                continue
            splitters.append(new_row)
    
    p1_answer = solve_p1(start, splitters)
    p2_answer = solve_p2(start, splitters, len(puzzle_raw[0]))

    print(f"P1 Answer: {p1_answer}\nP2 Answer: {p2_answer}")


# Store beams as their X coordinate only in a set. Then compare them row by row to the splitter positions and increment split counter
def solve_p1(start : tuple[int, int], splitters : list[list[tuple[int, int]]]) -> int:
    # Only keep track of the X coord. Set eliminates duplicates
    current_beams = {start}
    split_count = 0

    for row in splitters:
        hits = current_beams.intersection(row)
        # print(f"current beams: {current_beams}, row: {row}\nhits: {hits}")
        if hits:
            for hit in hits:
                current_beams = beam_split(current_beams, hit)
                split_count += 1

    return split_count


# Similar idea to p1, but major difference is to not merge the beams. 
# Instead, we know that each time a beam hits a splitter, the timeline splits into 2, and we can get the amount of timelines from the amount of beams that reach the end
# Therefore, keep track of each beam with a histogram of each X coordinate, and on each split, add the beam count to adjacent coordinates (see timeline_split())
def solve_p2(start : tuple[int, int], splitters : list[list[tuple[int, int]]], max_width : int) -> int:
    # Only keep track of the X coord. Set eliminates duplicates
    current_beams = {i:0 for i in range(max_width)}
    current_beams[start] = 1

    for row in splitters:
        hits = set(current_beams.keys()).intersection(row)
        # print(f"current beams: {current_beams}, row: {row}\nhits: {hits}")
        if hits:
            for hit in hits:
                current_beams = timeline_split(current_beams, hit)

    return sum(current_beams.values())


def beam_split(beams : set, splitter : int):
    try: 
        beams.add(splitter + 1)
        beams.add(splitter - 1)
        beams.remove(splitter)
    except:
        print(f"No such beam exists")

    return beams


def timeline_split(beams : dict, splitter : int):

    beams[splitter + 1] += beams[splitter]
    beams[splitter - 1] += beams[splitter]
    beams[splitter] = 0

    return beams


if __name__ == "__main__":
    main()
