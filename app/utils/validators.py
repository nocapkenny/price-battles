def validate_matrix(matrix: list[list[float]]) -> bool:
    if not matrix:
        return False

    row_length = len(matrix[0])

    return all(len(row) == row_length for row in matrix)