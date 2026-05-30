def validate_matrix(matrix: list) -> bool:
    """
    Проверяет корректность структуры и типов данных матрицы.
    Возвращает True, если матрица:
    1. Является непустым списком списков
    2. Имеет одинаковую длину строк
    3. Содержит только числа (int или float)
    """
    # 1. Проверка типа контейнера и пустоты
    if not isinstance(matrix, list) or not matrix:
        return False

    # 2. Проверка, что каждый элемент верхнего уровня — список
    if not all(isinstance(row, list) for row in matrix):
        return False

    # 3. Проверка одинаковой длины строк и числовых типов элементов
    first_row_len = len(matrix[0])
    for row in matrix:
        if len(row) != first_row_len:
            return False
        for val in row:
            if not isinstance(val, (int, float)):
                return False

    return True