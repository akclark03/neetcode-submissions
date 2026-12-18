class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sub_boxes = {(i, j): set() for i in range(3) for j in range(3)}
        rows = {i: set() for i in range(len(board))}
        cols = {j: set() for j in range(len(board))}
        for i in range(len(board)):
            for j in range(len(board[i])):
                if (
                    board[i][j] in rows[i]
                    or board[i][j] in cols[j]
                    or board[i][j] in sub_boxes[(i // 3, j // 3)]
                ):
                    return False
                if board[i][j] != ".":
                    rows[i].add(board[i][j])
                    cols[j].add(board[i][j])
                    sub_boxes[(i // 3, j // 3)].add(board[i][j])
        return True
