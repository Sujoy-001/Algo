"""Unit tests. Run with:  python -m unittest test_bst -v"""
import unittest
from bst import BST


def make_tree(words):
    t = BST()
    for w in words:
        t.insert(w)
    return t


class TestBST(unittest.TestCase):

    def test_insert_and_search(self):
        t = make_tree(["m", "c", "x"])
        self.assertIsNotNone(t.search("c"))
        self.assertIsNone(t.search("z"))
        self.assertEqual(t.size, 3)

    def test_no_duplicates(self):
        t = BST()
        self.assertTrue(t.insert("apple"))
        self.assertFalse(t.insert("apple"))
        self.assertFalse(t.insert("APPLE"))     # case is ignored
        self.assertEqual(t.size, 1)

    def test_in_order_is_sorted(self):
        t = make_tree(["pear", "apple", "mango", "kiwi", "zebra", "banana"])
        words = [w for w, _ in t.in_order()]
        self.assertEqual(words, ["apple", "banana", "kiwi", "mango", "pear", "zebra"])

    # ----- edge cases -----
    def test_empty_tree(self):
        t = BST()
        self.assertIsNone(t.search("a"))
        self.assertFalse(t.delete("a"))
        self.assertEqual(t.in_order(), [])
        self.assertEqual(t.height(), 0)

    def test_delete_leaf(self):
        t = make_tree(["m", "c", "x"])
        self.assertTrue(t.delete("c"))
        self.assertIsNone(t.search("c"))
        self.assertEqual(t.size, 2)

    def test_delete_one_child(self):
        t = make_tree(["m", "c", "x", "d"])   # c has only a right child (d)
        self.assertTrue(t.delete("c"))
        self.assertEqual([w for w, _ in t.in_order()], ["d", "m", "x"])

    def test_delete_two_children(self):
        t = make_tree(["m", "c", "x", "a", "e", "w", "z"])
        self.assertTrue(t.delete("c"))
        self.assertEqual([w for w, _ in t.in_order()], ["a", "e", "m", "w", "x", "z"])

    def test_delete_root(self):
        t = make_tree(["m", "c", "x"])
        self.assertTrue(t.delete("m"))
        self.assertEqual([w for w, _ in t.in_order()], ["c", "x"])

    def test_delete_until_empty(self):
        t = make_tree(["b", "a", "c"])
        for w in ["b", "a", "c"]:
            self.assertTrue(t.delete(w))
        self.assertIsNone(t.root)
        self.assertEqual(t.size, 0)

    def test_worst_case_height(self):
        sorted_words = ["w%03d" % i for i in range(100)]
        t = make_tree(sorted_words)
        self.assertEqual(t.height(), 100)       # it's basically a linked list

    def test_balanced_order_is_short(self):
        # inserting middle-first gives a nice short tree
        t = make_tree(["d", "b", "f", "a", "c", "e", "g"])
        self.assertEqual(t.height(), 3)

    def test_search_path(self):
        t = make_tree(["m", "c", "x", "a"])
        node, path = t.search_with_path("a")
        self.assertIsNotNone(node)
        self.assertEqual(path, ["m", "c", "a"])


if __name__ == "__main__":
    unittest.main()
