"""
Valida si un tablero de Sudoku 9x9 es válido.

Args:
    board: Lista de listas 9x9 con dígitos '1'-'9' o '.'

Returns:
    bool: True si es válido, False si no
"""
from typing import List

def isValidSudoku(board: List[List[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols=[set() for _ in range(9)]
    boxes=[set() for _ in range(9)]

    for i in range(9):
        for j in range(9):
            num= board[i][j]
            if num == ".":
                continue
            box_index = (i//3) * 3 + (j//3)
            if num in rows[i] or num in cols[j] or num in boxes[box_index]:
                return False
            else:
                rows[i].add(num)
                cols[j].add(num)
                boxes[box_index].add(num)
    
    return True

def isValidSudoku2(board: List[List[str]]) -> bool:
    n = len(board)
    boxes = [set() for _ in range(n)]
    rows = [set() for _ in range(n)]
    cols = [set() for _ in range(n)]

    for i in range(n):
        for j in range(n):
            content = board[i][j]
            if content == ".":
                continue
            box_index = 3 * (i // 3) + j // 3
            if content in cols[j] or content in rows[i] or content in boxes[box_index]:
                return False
            else:
                cols[j].add(content)
                rows[i].add(content)
                boxes[box_index].add(content)
    return True

board = [
    ["5","3",".",".","7",".",".",".","."]
    ,["6",".",".","1","9","5",".",".","."]
    ,[".","9","8",".",".",".",".","6","."]
    ,["8",".",".",".","6",".",".",".","3"]
    ,["4",".",".","8",".","3",".",".","1"]
    ,["7",".",".",".","2",".",".",".","6"]
    ,[".","6",".",".",".",".","2","8","."]
    ,[".",".",".","4","1","9",".",".","5"]
    ,[".",".",".",".","8",".",".","7","9"]]

board2 = [
    ["8","3",".",".","7",".",".",".","."]
    ,["6",".",".","1","9","5",".",".","."]
    ,[".","9","8",".",".",".",".","6","."]
    ,["8",".",".",".","6",".",".",".","3"]
    ,["4",".",".","8",".","3",".",".","1"]
    ,["7",".",".",".","2",".",".",".","6"]
    ,[".","6",".",".",".",".","2","8","."]
    ,[".",".",".","4","1","9",".",".","5"]
    ,[".",".",".",".","8",".",".","7","9"]]


print(isValidSudoku(board2))



print(isValidSudoku(board))