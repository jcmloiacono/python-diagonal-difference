"""Calculate the absolute difference between a square matrix's diagonals."""

import argparse
import json


def diagonal_difference(matrix):
    if not isinstance(matrix, (list, tuple)) or not matrix:
        raise ValueError('Provide a non-empty square matrix of integers.')
    size = len(matrix)
    for row in matrix:
        if not isinstance(row, (list, tuple)) or len(row) != size:
            raise ValueError('The matrix must be square.')
        if any(isinstance(value, bool) or not isinstance(value, int) for value in row):
            raise ValueError('Matrix values must be integers.')
    primary = sum(row[index] for index, row in enumerate(matrix))
    secondary = sum(row[size - index - 1] for index, row in enumerate(matrix))
    return abs(primary - secondary)


def main():
    parser = argparse.ArgumentParser(description='Calculate a square matrix diagonal difference.')
    parser.add_argument('matrix', help='non-empty square integer matrix as JSON')
    args = parser.parse_args()
    try:
        matrix = json.loads(args.matrix)
        print(diagonal_difference(matrix))
    except (ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
