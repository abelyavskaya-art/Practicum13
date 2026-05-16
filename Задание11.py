def sudoku(board: list[list[str]]) -> bool:
    """
    Checks if the doodle field 9x9 is correct.
    :param board: list[list[str]]
    :return: bool
    """
    # Checking the lines.
    for row in board:
        seen = set()
        for cell in row:
            if cell != '.':
                if cell in seen:
                    return False
                seen.add(cell)

    # Checking the columns.
    for col in range(9):
        seen = set()
        for row in range(9):
            cell = board[row][col]
            if cell != '.':
                if cell in seen:
                    return False
                seen.add(cell)

    # Checking the 3x3 subblocks.
    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            seen = set()
            for row_offset in range(3):
                for col_offset in range(3):
                    row = block_row + row_offset
                    col = block_col + col_offset
                    cell = board[row][col]
                    if cell != '.':
                        if cell in seen:
                            return False
                        seen.add(cell)

    return True


board = [input().split() for _ in range(9)]

if sudoku(board):
    print('true')
else:
    print('false')
