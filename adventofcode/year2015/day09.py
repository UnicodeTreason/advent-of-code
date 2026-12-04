import networkx
import sys
from itertools import permutations
from pathlib import Path


# --- Day 9: All in a Single Night ---
def part_one(input_data: list) -> int:
    """Calculate shortest distance between points

    Parameters
    ----------
    input_data: list
        List of strings containing the following elements:
            two locations and the distance between them

    Returns
    -------
    shortest_distance: int
    """

    shortest_distance = sys.maxsize
    graph = networkx.Graph()

    # Process Input
    for graph_edge in input_data:
        graph_edge_split = graph_edge.split(' ')
        graph.add_edge(str(graph_edge_split[0]), str(graph_edge_split[2]), weight=int(graph_edge_split[4]))

    # Note: TIL python3 can calculate all permutations of a list. Thankyou Tom.
    # Reference: https://github.com/tomp/AOC-2015/blob/master/day9/day9.py
    # Reference: https://docs.python.org/3/library/itertools.html#itertools.permutations
    all_permutations = permutations(graph)
    for permutation in all_permutations:
        weight = networkx.path_weight(graph, permutation, weight="weight")
        if weight < shortest_distance:
            shortest_distance = weight

    return shortest_distance


def part_two(input_data: list) -> int:
    """Calculate longest distance between points

    Parameters
    ----------
    input_data: list
        List of strings containing the following elements:
            two locations and the distance between them

    Returns
    -------
    longest_distance: int
    """

    longest_distance = 0
    graph = networkx.Graph()

    # Process Input
    for graph_edge in input_data:
        graph_edge_split = graph_edge.split(' ')
        graph.add_edge(str(graph_edge_split[0]), str(graph_edge_split[2]), weight=int(graph_edge_split[4]))

    # Note: TIL python3 can calculate all permutations of a list. Thankyou Tom.
    # Reference: https://github.com/tomp/AOC-2015/blob/master/day9/day9.py
    # Reference: https://docs.python.org/3/library/itertools.html#itertools.permutations
    all_permutations = permutations(graph)
    for permutation in all_permutations:
        weight = networkx.path_weight(graph, permutation, weight="weight")
        if weight > longest_distance:
            longest_distance = weight

    return longest_distance


if __name__ == "__main__":
    # Read input from disk cache
    path_inputs = Path(__file__).parent / 'inputs' / f'{Path(__file__).stem}_input.txt'

    # Parse input into usable format
    with path_inputs.open('r') as f:
        input_data = f.read().splitlines()

    print('Calculating Solutions...')
    print(f'Part 01: {part_one(input_data)}')
    print(f'Part 02: {part_two(input_data)}')
