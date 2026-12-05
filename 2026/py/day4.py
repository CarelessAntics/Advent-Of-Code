from aoc_util import format_input
import math

def main() -> None:
    puzzle_input: list[str] = format_input("../inputs/day4.txt", lambda x: x.split('\n'))
    print(p1_answer(puzzle_input))

def p1_answer(puzzle_in: list[str]) -> int:
    instruction_sum: int = 0
    for barcode in puzzle_in:

        # List the positions where the characters occur in the damaged barcode.
        # Also list the positions that are free to use in rebuilding
        positions: dict[str: list[int]] = {ch: [i for i, x in enumerate(barcode) if x == ch] for ch in set(barcode) if ch != '?'}
        free_slots: list[int] = [x for x in range(len(barcode)) if x not in positions.values()]

        # If the positions dictionary ends up empty, that means the whole barcode is fucked, and can be filled with a single value
        if not positions:
            instruction_sum += 1
            continue

        # Instruction is always at the very least as long as the count of unique symbols present
        num_uniques: int = len(set(filter(lambda ch: ch != '?', barcode)))
        min_instructions = num_uniques

        # Attempt to build a valid instruction with a fixed length, starting from the minimum viable
        for instruction_count in range(min_instructions, len(barcode) + 1):
            instruction: list[str] = ['?'] * instruction_count

            # Find places one by one for each character
            for ch, pos in positions.items():
                for p in pos:
                    # Skip symbols that fit in the minimum instruction length. Their places are fixed
                    if p < min_instructions:
                        instruction[p] = ch
                        continue

                    # For the symbols outside minimum range, try them in the free slots and see if they align
                    for slot in free_slots:
                        try:
                            if instruction[slot] != '?':
                                continue
                        except IndexError:
                            break

                        # Using the free slot as an offset, see if any of the position indices are divisible by the current instruction count
                        # This should account for duplicate symbols
                        if any((p - slot) % instruction_count == 0 for p in pos):
                            instruction[slot] = ch

            if is_instruction_valid(barcode, instruction):
                '''repeat = math.ceil(len(barcode) / len(instruction))
                rebuilt_barcode = ''.join(instruction * repeat)[:len(barcode)]
                print(f"instruction: {instruction}, length {len(instruction)}. original barcode: {barcode} rebuilt_barcode: {rebuilt_barcode}")'''
                instruction_sum += len(instruction)
                break

    return instruction_sum

# Rebuild the barcode from the instruction and compare it to the original barcode
def is_instruction_valid(barcode : str, instruction : str) -> bool:
    repeat = math.ceil(len(barcode) / len(instruction))
    rebuilt_barcode = ''.join(instruction * repeat)[:len(barcode)]
    '''print(f"instruction: {instruction}, length {len(instruction)}. original barcode: {barcode} rebuilt_barcode: {rebuilt_barcode}")
    print(list(zip(barcode, rebuilt_barcode)))
    print([a == b for a, b in zip(barcode, rebuilt_barcode) if a != '?'])
    print(all(a == b for a, b in zip(barcode, rebuilt_barcode) if a != '?'))'''

    return all(a == b for a, b in zip(barcode, rebuilt_barcode) if a != '?')
        

if __name__ == "__main__":
    main()