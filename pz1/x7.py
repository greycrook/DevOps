def minefield(rows: int, cols: int, mines: list[tuple[int, int]]) -> list[list[str]]:
    field = [["."] * cols for _ in range(rows)]
    for row, col in mines:
        field[row][col] = "*"
    return field
