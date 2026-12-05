import random
from sudoko import Sudoko, SIZE, EMPTY
from ac3 import AC3


class TreeNode:
    def __init__(self, move, kind, board, parent):
        self.move = move
        self.kind = kind
        self.board = [row[:] for row in board]
        self.parent = parent
        self.status = ""
        self.empty_cell = None
        self.children = []
        if parent != None:
            parent.children.append(self)


class Backtracking:
    def __init__(self, board, shuffle=False):
        self.board = board
        self.shuffle = shuffle
        self.csp = AC3(board)
        self.steps = []
        self.root = TreeNode(None, "start", board.board, None)

    def assign_singletons(self, node):
        for row in range(SIZE):
            for col in range(SIZE):
                if self.board.board[row][col] == EMPTY and len(self.csp.domains[(row,col)]) == 1:
                    num = self.csp.domains[(row,col)][0]
                    self.board.place(row, col, num)
                    self.steps.append((row,col,num))
                    node = TreeNode(((row,col),num), "AC-3", self.board.board, node)
        return node

    def mrv(self):
        best = None

        for row in range(SIZE):
            for col in range(SIZE):
                if self.board.board[row][col] != EMPTY:
                    continue
                if best == None or len(self.csp.domains[(row,col)]) < len(self.csp.domains[best]):
                    best = (row,col)

        return best

    def solve(self, node=None):
        if node == None:
            node = self.root

        if not self.csp.ac3():
            node.empty_cell = self.csp.empty_cell
            node.status = "dead end"
            return False

        node = self.assign_singletons(node)
        if self.board.is_full():
            self.mark_path(node)
            return True

        cell = self.mrv()
        values = self.csp.domains[cell][:]
        if self.shuffle:
            random.shuffle(values)

        for value in values:
            saved_domains = self.csp.copy_domains()
            saved_board = [row[:] for row in self.board.board]
            saved_steps = len(self.steps)

            row, col = cell
            self.csp.domains[cell] = [value]
            self.board.place(row, col, value)
            self.steps.append((row,col,value))
            child = TreeNode((cell,value), "guess", self.board.board, node)

            if self.solve(child):
                return True

            self.csp.domains = saved_domains
            self.board.board = saved_board
            self.steps = self.steps[:saved_steps]

        return False

    def mark_path(self, node):
        node.status = "solved"
        node = node.parent
        while node != None:
            node.status = "path"
            node = node.parent


def generate_puzzle(empty_cells):
    board = Sudoko()
    Backtracking(board, shuffle=True).solve()

    cells = []
    for row in range(SIZE):
        for col in range(SIZE):
            cells.append((row,col))
    random.shuffle(cells)

    for i in range(empty_cells):
        row, col = cells[i]
        board.remove(row, col)

    return board
