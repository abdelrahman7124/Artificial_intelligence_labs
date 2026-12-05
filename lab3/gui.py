import time
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from sudoko import Sudoko, SIZE, EMPTY
from backtracking import Backtracking, generate_puzzle
from tree_gui import TreeGUI

DIFFICULTY = {
    "easy": 35,
    "intermediate": 45,
    "hard": 70,
}

DIGITS = ("1", "2", "3", "4", "5", "6", "7", "8", "9")


class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        self.cells = [[None for _ in range(SIZE)] for _ in range(SIZE)]
        self.notes = [[[] for _ in range(SIZE)] for _ in range(SIZE)]
        self.note_labels = [[None for _ in range(SIZE)] for _ in range(SIZE)]
        self.tree = None

        self.draw_grid()

        self.controls = tk.Frame(root)
        self.controls.pack(pady=5)

        self.label_difficulty = tk.Label(self.controls, text="Difficulty")
        self.difficulty_variable = tk.StringVar(value="easy")
        self.dropdown_difficulty = ttk.Combobox(self.controls, textvariable=self.difficulty_variable,
                                values=list(DIFFICULTY), state="readonly", width=12)
        self.new_puzzle_button = tk.Button(self.controls, text="New puzzle", command=self.new_puzzle)
        self.clear_button = tk.Button(self.controls, text="Clear board", command=self.clear_board)
        self.solve_button = tk.Button(self.controls, text="Solve", command=self.solve)
        self.pencil_variable = tk.BooleanVar(value=False)
        self.pencil_check = tk.Checkbutton(self.controls, text="Pencil", variable=self.pencil_variable)
        self.tree_button = tk.Button(self.controls, text="Show tree", command=self.show_tree)

        self.label_difficulty.grid(row=0, column=0, padx=5)
        self.dropdown_difficulty.grid(row=0, column=1, padx=5)
        self.new_puzzle_button.grid(row=0, column=2, padx=5)
        self.clear_button.grid(row=1, column=0, pady=5)
        self.solve_button.grid(row=1, column=1, pady=5)
        self.pencil_check.grid(row=1, column=2, pady=5)
        self.tree_button.grid(row=2, column=1, pady=5)

        self.status = tk.Label(root, text="Mode 1: New puzzle then Solve | Mode 2: Clear board, type a puzzle then Solve")
        self.status.pack(pady=5)

    def draw_grid(self):
        board_frame = tk.Frame(self.root, bg="black")
        board_frame.pack(padx=10, pady=10)
        check = (self.root.register(self.only_digit), "%P")

        for box_row in range(3):
            for box_col in range(3):
                box = tk.Frame(board_frame, bg="black")
                box.grid(row=box_row, column=box_col, padx=2, pady=2)
                for i in range(3):
                    for j in range(3):
                        cell = tk.Entry(box, width=2, font=("Arial", 22), justify="center",
                                        validate="key", validatecommand=check, readonlybackground="lightgray")
                        cell.grid(row=i, column=j, padx=1, pady=1)
                        cell.row = box_row * 3 + i
                        cell.col = box_col * 3 + j
                        cell.bind("<KeyPress>", self.pencil_key)
                        cell.bind("<KeyRelease>", self.check_cell)
                        self.cells[cell.row][cell.col] = cell

                        note = tk.Label(box, font=("Courier", 7), bg=cell.cget("background"), padx=0, pady=0)
                        note.row = cell.row
                        note.col = cell.col
                        note.bind("<Button-1>", self.click_note)
                        self.note_labels[cell.row][cell.col] = note

    def only_digit(self, text):
        if text == "":
            return True
        return len(text) == 1 and text in "123456789"

    def read_board(self):
        board = Sudoko()
        for row in range(SIZE):
            for col in range(SIZE):
                text = self.cells[row][col].get()
                if text != "":
                    board.place(row,col,int(text))
        return board

    def show_board(self, board):
        for row in range(SIZE):
            for col in range(SIZE):
                cell = self.cells[row][col]
                cell.config(state="normal", fg="black")
                cell.delete(0, "end")
                self.notes[row][col] = []
                self.show_notes(row, col)
                num = board.board[row][col]
                if num != EMPTY:
                    cell.insert(0, str(num))
                    cell.config(state="readonly")

    def clear_board(self):
        self.show_board(Sudoko())
        self.status.config(text="Type your puzzle then press Solve")

    def new_puzzle(self):
        difficulty = self.difficulty_variable.get()
        empty_cells = DIFFICULTY[difficulty]
        puzzle = generate_puzzle(empty_cells)
        self.show_board(puzzle)
        self.status.config(text=f"New {difficulty} puzzle ({empty_cells} empty cells) press Solve")

    def check_cell(self, event):
        cell = event.widget
        key = event.keysym
        if key not in DIGITS and key != "BackSpace":
            return
        if self.pencil_variable.get():
            return

        text = cell.get()
        if text == "":
            cell.config(fg="black")
            return

        self.notes[cell.row][cell.col] = []
        self.show_notes(cell.row, cell.col)
        board = self.read_board()
        if board.is_valid(cell.row,cell.col,int(text)):
            cell.config(fg="black")
        else:
            cell.config(fg="red")
        if board.is_full() and board.is_board_valid():
            self.status.config(text="Solved! Well done")

    def pencil_key(self, event):
        cell = event.widget
        if not self.pencil_variable.get():
            return

        key = event.keysym
        notes = self.notes[cell.row][cell.col]

        if key == "BackSpace":
            notes.clear()
            self.show_notes(cell.row, cell.col)
            return "break"

        if key in DIGITS:
            if cell.get() == "":
                num = int(key)
                if num in notes:
                    notes.remove(num)
                else:
                    notes.append(num)
                self.show_notes(cell.row, cell.col)
            return "break"

    def show_notes(self, row, col):
        note = self.note_labels[row][col]
        notes = self.notes[row][col]

        if len(notes) == 0 or self.cells[row][col].get() != "":
            note.place_forget()
            return

        text = ""
        for num in range(1, SIZE + 1):
            if num in notes:
                text += str(num)
            else:
                text += " "
            if num % 3 != 0:
                text += " "
            elif num != SIZE:
                text += "\n"

        note.config(text=text)
        note.place(in_=self.cells[row][col], relx=0.5, rely=0.5, anchor="center")

    def click_note(self, event):
        self.cells[event.widget.row][event.widget.col].focus_set()

    def solve(self):
        board = self.read_board()
        if not board.is_board_valid():
            messagebox.showerror("Invalid puzzle", "The puzzle breaks the Sudoku rules")
            return

        start = time.perf_counter()
        work = Sudoko(board.board)
        solver = Backtracking(work)
        solved = solver.solve()
        elapsed = (time.perf_counter() - start) * 1000
        self.tree = solver.root

        if not solved:
            messagebox.showerror("No solution", "This puzzle has no solution")
            return

        self.status.config(text=f"Solved in {elapsed:.1f} ms")
        self.animate(solver.steps,0)

    def animate(self, steps, i):
        if i == len(steps):
            return
        row,col,num = steps[i]
        cell = self.cells[row][col]
        cell.insert(0, str(num))
        cell.config(fg="blue")
        self.notes[row][col] = []
        self.show_notes(row, col)
        self.root.after(30,self.animate,steps,i + 1)

    def show_tree(self):
        if self.tree == None:
            messagebox.showerror("No tree", "Solve a puzzle first")
            return
        TreeGUI(self.root, self.tree)


if __name__ == "__main__":
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()
