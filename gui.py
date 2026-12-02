"""
gui.py - Tkinter visualizer for the BST dictionary.

Run:  python gui.py

The tree is redrawn after every operation. Search highlights the path
it walked (orange) and the node it found (green).
"""
import tkinter as tk
from tkinter import filedialog, messagebox
from bst import BST

NODE_R = 18        # node radius
X_GAP = 46         # horizontal space between nodes
Y_GAP = 64         # vertical space between levels
MARGIN = 40


class App:
    def __init__(self, root):
        self.root = root
        root.title("BST Mini-Dictionary")
        self.tree = BST()
        self.path = []          # words to highlight (search path)
        self.found = None       # word to highlight in green

        # ---- top row: inputs and buttons ----
        top = tk.Frame(root)
        top.pack(fill="x", padx=8, pady=6)

        tk.Label(top, text="Word:").grid(row=0, column=0)
        self.word_entry = tk.Entry(top, width=16)
        self.word_entry.grid(row=0, column=1, padx=4)
        tk.Label(top, text="Meaning:").grid(row=0, column=2)
        self.meaning_entry = tk.Entry(top, width=34)
        self.meaning_entry.grid(row=0, column=3, padx=4)

        tk.Button(top, text="Insert", command=self.do_insert).grid(row=0, column=4, padx=2)
        tk.Button(top, text="Search", command=self.do_search).grid(row=0, column=5, padx=2)
        tk.Button(top, text="Delete", command=self.do_delete).grid(row=0, column=6, padx=2)

        row2 = tk.Frame(root)
        row2.pack(fill="x", padx=8)
        tk.Button(row2, text="Load file...", command=self.do_load).pack(side="left", padx=2)
        tk.Button(row2, text="Print in-order", command=self.do_inorder).pack(side="left", padx=2)
        tk.Button(row2, text="Clear tree", command=self.do_clear).pack(side="left", padx=2)
        self.info = tk.Label(row2, text="", anchor="e")
        self.info.pack(side="right")

        # ---- canvas with scrollbars ----
        mid = tk.Frame(root)
        mid.pack(fill="both", expand=True, padx=8, pady=6)
        self.canvas = tk.Canvas(mid, bg="white", width=900, height=420)
        xbar = tk.Scrollbar(mid, orient="horizontal", command=self.canvas.xview)
        ybar = tk.Scrollbar(mid, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(xscrollcommand=xbar.set, yscrollcommand=ybar.set)
        xbar.pack(side="bottom", fill="x")
        ybar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # ---- bottom: message + log ----
        self.message = tk.Label(root, text="Ready.", anchor="w", fg="#333")
        self.message.pack(fill="x", padx=8)
        self.log = tk.Text(root, height=6, state="disabled")
        self.log.pack(fill="x", padx=8, pady=6)

        self.word_entry.bind("<Return>", lambda e: self.do_insert())
        self.redraw()

    # ---------- helpers ----------
    def say(self, text):
        self.message.config(text=text)
        self.log.config(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def get_word(self):
        w = self.word_entry.get().strip()
        if w == "":
            messagebox.showinfo("Oops", "Type a word first.")
            return None
        return w

    # ---------- button handlers ----------
    def do_insert(self):
        w = self.get_word()
        if w is None:
            return
        if self.tree.insert(w, self.meaning_entry.get().strip()):
            self.say(f"Inserted '{w.lower()}'.")
        else:
            self.say(f"'{w.lower()}' is already in the tree - skipped.")
        self.path, self.found = [], None
        self.word_entry.delete(0, "end")
        self.meaning_entry.delete(0, "end")
        self.redraw()

    def do_search(self):
        w = self.get_word()
        if w is None:
            return
        node, path = self.tree.search_with_path(w)
        self.path = path
        if node is not None:
            self.found = node.word
            self.say(f"Found '{node.word}' after {len(path)} step(s): {node.meaning or '(no meaning)'}")
        else:
            self.found = None
            self.say(f"'{w.lower()}' not found ({len(path)} node(s) checked).")
        self.redraw()

    def do_delete(self):
        w = self.get_word()
        if w is None:
            return
        if self.tree.delete(w):
            self.say(f"Deleted '{w.lower()}'.")
        else:
            self.say(f"Can't delete '{w.lower()}': not in the tree.")
        self.path, self.found = [], None
        self.redraw()

    def do_load(self):
        name = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All", "*.*")])
        if not name:
            return
        try:
            added, skipped = self.tree.load_file(name)
        except OSError as e:
            messagebox.showerror("Error", str(e))
            return
        self.say(f"Loaded file: {added} added, {skipped} duplicate(s) skipped.")
        self.path, self.found = [], None
        self.redraw()

    def do_inorder(self):
        words = [w for w, _ in self.tree.in_order()]
        if len(words) == 0:
            self.say("In-order: (tree is empty)")
        else:
            self.say("In-order: " + ", ".join(words))
        print("--- in-order ---")
        self.tree.print_in_order()

    def do_clear(self):
        self.tree = BST()
        self.path, self.found = [], None
        self.say("Tree cleared.")
        self.redraw()

    # ---------- drawing ----------
    def layout(self):
        """Give every node an x,y position.
        x = its position in the in-order sequence, y = its depth.
        Done with a stack (not recursion) so deep trees don't crash."""
        order = []
        stack = []
        cur = self.tree.root
        depth_of = []                      # parallel stack of depths
        cur_depth = 0
        while cur is not None or len(stack) > 0:
            while cur is not None:
                stack.append(cur)
                depth_of.append(cur_depth)
                cur = cur.left
                cur_depth += 1
            cur = stack.pop()
            cur_depth = depth_of.pop()
            cur.px = MARGIN + len(order) * X_GAP
            cur.py = MARGIN + cur_depth * Y_GAP
            order.append(cur)
            cur = cur.right
            cur_depth += 1
        return order

    def redraw(self):
        self.canvas.delete("all")
        nodes = self.layout()

        # edges first so circles sit on top of the lines
        for n in nodes:
            for child in (n.left, n.right):
                if child is not None:
                    self.canvas.create_line(n.px, n.py, child.px, child.py, fill="#888")

        for n in nodes:
            color = "#cfe8ff"
            if n.word in self.path:
                color = "#ffd180"
            if n.word == self.found:
                color = "#8be08b"
            self.canvas.create_oval(n.px - NODE_R, n.py - NODE_R, n.px + NODE_R, n.py + NODE_R,
                                    fill=color, outline="#444")
            label = n.word if len(n.word) <= 6 else n.word[:5] + "~"
            self.canvas.create_text(n.px, n.py, text=label, font=("Arial", 8))

        w = MARGIN * 2 + max(len(nodes), 1) * X_GAP
        h = MARGIN * 2 + max(self.tree.height(), 1) * Y_GAP
        self.canvas.configure(scrollregion=(0, 0, w, h))
        self.info.config(text=f"nodes: {self.tree.size}   height: {self.tree.height()}")


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()
