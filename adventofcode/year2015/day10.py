from pathlib import Path
from itertools import groupby


# --- Day 10: Elves Look, Elves Say ---
def part_one(input_data: str, iteration_count: int = 40) -> int:
    """Calculate length of final game result at x iterations

    Parameters
    ----------
    input_data: str
        A string containing the following elements:
            A single int acting as the starting point for https://en.wikipedia.org/wiki/Look-and-say_sequence

    iteration_count: int
        An int containing the following elements:
            An int defining how many loops of the game to play

    Returns
    -------
    result_length: int
    """

    result = ''
    # Split string into int groups
    input_data_split = ["".join(group) for _, group in groupby(input_data)]

    while iteration_count > 0:
        iteration_count -= 1
        result = ''
        # Split string into int groups
        input_data_split = ["".join(group) for _, group in groupby(input_data)]
        for int_group in input_data_split:
            result += str(len(int_group))  # Count of int
            result += str(int_group[0])  # Int itself
        input_data = result

    result_length = len(result)
    return result_length


def part_two(input_data: str, iteration_count: int = 50) -> int:
    """Calculate length of final game result at x iterations

    Parameters
    ----------
    input_data: str
        A string containing the following elements:
            A single int acting as the starting point for https://en.wikipedia.org/wiki/Look-and-say_sequence

    iteration_count: int
        An int containing the following elements:
            An int defining how many loops of the game to play

    Returns
    -------
    result_length: int
    """

    result = ''
    input_data_split = ["".join(group) for _, group in groupby(input_data)]

    while iteration_count > 0:
        iteration_count -= 1
        result = ''
        input_data_split = ["".join(group) for _, group in groupby(input_data)]
        for int_group in input_data_split:
            result += str(len(int_group))
            result += str(int_group[0])
        input_data = result

    result_length = len(result)
    return result_length


if __name__ == "__main__":
    # Read input from disk cache
    path_inputs = Path(__file__).parent / '.cache' / f'{Path(__file__).stem}_input.txt'

    # Parse input into usable format
    with path_inputs.open('r') as f:
        input_data = f.read()

    print('Calculating Solutions...')
    print(f'Part 01: {part_one(input_data)}')
    print(f'Part 02: {part_two(input_data)}')
