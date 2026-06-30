import tkinter as tk
from tkinter import messagebox

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def insert(self, item, position):
        if position < 0 or position > len(self.items):
            raise IndexError("Invalid position")
        self.items.insert(position, item)

    def delete(self, position):
        if position < 0 or position >= len(self.items):
            raise IndexError("Invalid position")
        return self.items.pop(position)

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from an empty stack")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def traverse(self):
        if self.is_empty():
            raise IndexError("Cannot traverse an empty stack")
        return " <- ".join(self.items)

    def __str__(self):
        return " <- ".join(reversed(self.items)) if self.items else "Stack is empty"


# --- GUI Implementation ---
class StackGUI:
    def __init__(self, root):
        self.stack = Stack()
        self.root = root
        self.root.title("Interactive Stack Operations")

        # Entry for item
        self.entry_item = tk.Entry(root, width=20)
        self.entry_item.grid(row=0, column=0, padx=5, pady=5)

        # Entry for position
        self.entry_pos = tk.Entry(root, width=5)
        self.entry_pos.grid(row=0, column=1, padx=5, pady=5)

        # Buttons
        tk.Button(root, text="Insert", command=self.insert_item).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(root, text="Delete", command=self.delete_item).grid(row=0, column=3, padx=5, pady=5)
        tk.Button(root, text="Peek", command=self.peek_item).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(root, text="Size", command=self.size_stack).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(root, text="Traverse", command=self.traverse_stack).grid(row=1, column=2, padx=5, pady=5)

        # Display area
        self.display = tk.Listbox(root, width=40, height=10)
        self.display.grid(row=2, column=0, columnspan=4, padx=5, pady=5)

        self.update_display()

    def insert_item(self):
        item = self.entry_item.get()
        try:
            pos = int(self.entry_pos.get())
            self.stack.insert(item, pos)
            messagebox.showinfo("Insert", f"'{item}' inserted at position {pos}")
        except ValueError:
            messagebox.showerror("Error", "Position must be an integer")
        except IndexError as e:
            messagebox.showerror("Error", str(e))
        self.update_display()

    def delete_item(self):
        try:
            pos = int(self.entry_pos.get())
            item = self.stack.delete(pos)
            messagebox.showinfo("Delete", f"'{item}' deleted from position {pos}")
        except ValueError:
            messagebox.showerror("Error", "Position must be an integer")
        except IndexError as e:
            messagebox.showerror("Error", str(e))
        self.update_display()

    def peek_item(self):
        try:
            item = self.stack.peek()
            messagebox.showinfo("Peek", f"Top item: {item}")
        except IndexError as e:
            messagebox.showerror("Error", str(e))

    def size_stack(self):
        size = self.stack.size()
        messagebox.showinfo("Size", f"Stack size: {size}")

    def traverse_stack(self):
        try:
            contents = self.stack.traverse()
            messagebox.showinfo("Traverse", f"Stack contents: {contents}")
        except IndexError as e:
            messagebox.showerror("Error", str(e))

    def update_display(self):
        self.display.delete(0, tk.END)
        for item in reversed(self.stack.items):
            self.display.insert(tk.END, item)


if __name__ == "__main__":
    root = tk.Tk()
    app = StackGUI(root)
    root.mainloop()
