import tkinter as tk
from sudoko import SIZE, EMPTY

CELL = 8
NODE_W = 90
NODE_H = 104
X_GAP = 15
Y_GAP = 30


class TreeGUI:
    def __init__(self, root, tree):
        self.next_x = 20

        self.window = tk.Toplevel(root)
        self.window.title("Search tree")
        self.canvas = tk.Canvas(self.window, width=900, height=600, bg="white")
        self.scroll_x = tk.Scrollbar(self.window, orient="horizontal", command=self.canvas.xview)
        self.scroll_y = tk.Scrollbar(self.window, orient="vertical", command=self.canvas.yview)
        self.canvas.config(xscrollcommand=self.scroll_x.set, yscrollcommand=self.scroll_y.set)

        self.scroll_x.pack(side="bottom", fill="x")
        self.scroll_y.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.create_text(20, 15, anchor="w", font=("Arial", 9),
                                text="blue = filled by AC-3   orange = guess   red cell = empty domain   green = path to the solution   red = backtracked")
        self.place_nodes(tree, 0)
        self.draw_node(tree)
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    def place_nodes(self, node, depth):
        if len(node.children) == 0:
            node.x = self.next_x
            self.next_x += NODE_W + X_GAP
        else:
            for child in node.children:
                self.place_nodes(child, depth + 1)
            node.x = (node.children[0].x + node.children[-1].x) / 2
        node.y = 50 + depth * (NODE_H + Y_GAP)

    def draw_cell(self, left, top, cell, color):
        row, col = cell
        self.canvas.create_rectangle(left + col * CELL, top + row * CELL, left + col * CELL + CELL, top + row * CELL + CELL,
                                     fill=color, outline="")

    def draw_node(self, node):
        if node.status == "solved" or node.status == "path":
            color = "green"
        else:
            color = "red"
        self.canvas.create_rectangle(node.x, node.y, node.x + NODE_W, node.y + NODE_H, outline=color, width=2)

        left = node.x + 9
        top = node.y + 5
        if node.kind == "AC-3":
            self.draw_cell(left, top, node.move[0], "lightblue")
        if node.kind == "guess":
            self.draw_cell(left, top, node.move[0], "orange")
        if node.empty_cell != None:
            self.draw_cell(left, top, node.empty_cell, "red")

        for i in range(SIZE + 1):
            width = 1
            if i % 3 == 0:
                width = 2
            self.canvas.create_line(left, top + i * CELL, left + SIZE * CELL, top + i * CELL, width=width)
            self.canvas.create_line(left + i * CELL, top, left + i * CELL, top + SIZE * CELL, width=width)

        for row in range(SIZE):
            for col in range(SIZE):
                num = node.board[row][col]
                if num != EMPTY:
                    self.canvas.create_text(left + col * CELL + CELL / 2, top + row * CELL + CELL / 2, text=str(num), font=("Arial", 5))

        if node.kind == "start":
            text = "start"
        elif node.status == "solved":
            text = "solved"
        elif node.status == "dead end":
            text = "empty domain\nbacktrack"
        elif node.status == "path":
            text = node.kind
        else:
            text = node.kind + " (undone)"
        self.canvas.create_text(node.x + NODE_W / 2, node.y + NODE_H - 12, text=text, font=("Arial", 7), justify="center")

        for child in node.children:
            self.canvas.create_line(node.x + NODE_W / 2, node.y + NODE_H, child.x + NODE_W / 2, child.y - 16)
            row, col = child.move[0]
            self.canvas.create_text(child.x + NODE_W / 2, child.y - 8, text=f"({row},{col}) = {child.move[1]}", font=("Arial", 8))
            self.draw_node(child)
