"""
bst.py - a Binary Search Tree dictionary (word -> meaning).

Everything here is written by hand. No dict/set/sort/heapq is used
for the tree itself. I used loops instead of recursion on purpose,
because inserting sorted words makes the tree very deep and recursion
would crash on big inputs.
"""


class Node:
    def __init__(self, word, meaning=""):
        self.word = word
        self.meaning = meaning
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    # ---------- insert: O(h) ----------
    def insert(self, word, meaning=""):
        """Add a word. Returns False (and changes nothing) if it already exists."""
        word = word.strip().lower()
        if word == "":
            return False

        new_node = Node(word, meaning)
        if self.root is None:
            self.root = new_node
            self.size = 1
            return True

        cur = self.root
        while True:
            if word == cur.word:
                return False            # no duplicates allowed
            if word < cur.word:
                if cur.left is None:
                    cur.left = new_node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = new_node
                    break
                cur = cur.right

        self.size += 1
        return True

    # ---------- search: O(h) ----------
    def search(self, word):
        """Return the node if found, otherwise None."""
        node, _ = self.search_with_path(word)
        return node

    def search_with_path(self, word):
        """Same as search, but also returns the words we visited on the way.
        The GUI uses the path to highlight the search."""
        word = word.strip().lower()
        path = []
        cur = self.root
        while cur is not None:
            path.append(cur.word)
            if word == cur.word:
                return cur, path
            if word < cur.word:
                cur = cur.left
            else:
                cur = cur.right
        return None, path

    # ---------- delete: O(h) ----------
    def delete(self, word):
        """Remove a word. Returns True if it was there, False if not."""
        word = word.strip().lower()

        # first find the node and remember its parent
        parent = None
        cur = self.root
        while cur is not None and cur.word != word:
            parent = cur
            if word < cur.word:
                cur = cur.left
            else:
                cur = cur.right

        if cur is None:
            return False

        # Case 3: two children. Replace it with the in-order successor
        # (smallest node in the right subtree), then delete that node instead.
        if cur.left is not None and cur.right is not None:
            succ_parent = cur
            succ = cur.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left
            cur.word = succ.word
            cur.meaning = succ.meaning
            cur = succ
            parent = succ_parent

        # Case 1 and 2: zero or one child. Just link the parent to the child.
        if cur.left is not None:
            child = cur.left
        else:
            child = cur.right

        if parent is None:
            self.root = child
        elif parent.left is cur:
            parent.left = child
        else:
            parent.right = child

        self.size -= 1
        return True

    # ---------- in-order: O(n) ----------
    def in_order(self):
        """List of (word, meaning) in alphabetical order."""
        result = []
        stack = []
        cur = self.root
        while cur is not None or len(stack) > 0:
            while cur is not None:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            result.append((cur.word, cur.meaning))
            cur = cur.right
        return result

    def print_in_order(self):
        for word, meaning in self.in_order():
            if meaning:
                print(f"{word}: {meaning}")
            else:
                print(word)

    # ---------- height: O(n) ----------
    def height(self):
        """Number of levels (empty tree = 0, single node = 1)."""
        if self.root is None:
            return 0
        level = [self.root]
        h = 0
        while len(level) > 0:
            h += 1
            next_level = []
            for node in level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            level = next_level
        return h

    # ---------- load from file ----------
    def load_file(self, filename):
        """Each line is either 'word' or 'word: meaning'.
        Returns (added, skipped_duplicates)."""
        added = 0
        skipped = 0
        with open(filename, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                if ":" in line:
                    word, meaning = line.split(":", 1)
                else:
                    word, meaning = line, ""
                if self.insert(word, meaning.strip()):
                    added += 1
                else:
                    skipped += 1
        return added, skipped
