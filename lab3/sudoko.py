EMPTY = 0
SIZE = 9
BOX = 3


class Sudoko:
    def __init__(self, grid=None):
        if grid == None:
            self.board = [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]
        else:
            self.board = [row[:] for row in grid]

    def is_valid(self, row, col, num):
        for c in range(SIZE):
            if c != col and self.board[row][c] == num:
                return False

        for r in range(SIZE):
            if r != row and self.board[r][col] == num:
                return False

        box_row = (row // BOX) * BOX
        box_col = (col // BOX) * BOX
        for r in range(box_row, box_row + BOX):
            for c in range(box_col, box_col + BOX):
                if (r, c) != (row, col) and self.board[r][c] == num:
                    return False

        return True

    def find_empty(self):
        for row in range(SIZE):
            for col in range(SIZE):
                if self.board[row][col] == 0:
                    return (row,col)
        return None

    def is_full(self):
        return self.find_empty() == None

    def place(self, row, col, num):
        self.board[row][col] = num

    def remove(self, row, col):
        self.board[row][col] = EMPTY

    def is_board_valid(self):
        for row in range(SIZE):
            for col in range(SIZE):
                num = self.board[row][col]
                if num != 0 and not self.is_valid(row,col,num):
                    return False
        return True
