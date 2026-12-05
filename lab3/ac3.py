from sudoko import SIZE, BOX, EMPTY


class AC3:
    def __init__(self, board):
        self.board = board
        self.domains = {}
        self.neighbors = {}
        self.empty_cell = None

        for row in range(SIZE):
            for col in range(SIZE):
                self.neighbors[(row,col)] = self.get_neighbors(row, col)

        self.initial_domains()

    def get_neighbors(self, row, col):
        neighbors = set()

        for c in range(SIZE):
            neighbors.add((row,c))

        for r in range(SIZE):
            neighbors.add((r,col))

        box_row = (row // BOX) * BOX
        box_col = (col // BOX) * BOX
        for r in range(box_row, box_row + BOX):
            for c in range(box_col, box_col + BOX):
                neighbors.add((r,c))

        neighbors.remove((row,col))
        return neighbors

    def initial_domains(self):
        for row in range(SIZE):
            for col in range(SIZE):
                num = self.board.board[row][col]
                if num != EMPTY:
                    self.domains[(row,col)] = [num]
                else:
                    self.domains[(row,col)] = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    def remove_inconsistent_values(self, cell, neighbor):
        if len(self.domains[neighbor]) == 1:
            x = self.domains[neighbor][0]
            if x in self.domains[cell]:
                self.domains[cell].remove(x)
                return True
        return False

    def ac3(self):
        queue = []
        for cell in self.neighbors:
            for neighbor in self.neighbors[cell]:
                queue.append((cell,neighbor))

        while len(queue) > 0:
            cell, neighbor = queue.pop(0)

            if self.remove_inconsistent_values(cell, neighbor):
                if len(self.domains[cell]) == 0:
                    self.empty_cell = cell
                    return False

                for other in self.neighbors[cell]:
                    if other != neighbor:
                        queue.append((other,cell))

        return True

    def copy_domains(self):
        copy = {}
        for cell in self.domains:
            copy[cell] = self.domains[cell][:]
        return copy
