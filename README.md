# BST Mini-Dictionary

Term project - Algorithms and Lab (Topic 4: BST Mini-Dictionary), Sejong University.

A dictionary (word -> meaning) stored in a Binary Search Tree that we
wrote ourselves, with a Tkinter visualizer that redraws the tree after every operation.

## Files

| File | What it does |
|------|--------------|
| `bst.py` | The BST: insert, search, delete, in-order, height, load from file |
| `gui.py` | Tkinter tree visualizer |
| `test_bst.py` | Unit tests (including edge cases) |
| `benchmark.py` | Empirical check: random vs. sorted insertion |
| `words.txt` | Sample word list (`word: meaning` per line) |

## How to run

Needs Python 3.8+ (Tkinter comes with the normal Python installer; on Ubuntu: `sudo apt install python3-tk`).
No other libraries.

```
python gui.py                    # visualizer
python -m unittest test_bst -v   # tests
python benchmark.py              # timing / height comparison
```

In the GUI: type a word (and optional meaning), press Insert / Search / Delete.
"Load file..." reads a text file, one entry per line (`word` or `word: meaning`).
Search colors the path it walked orange and the found node green.

## Complexity (h = height of the tree, n = number of words)

| Operation | Average (random order) | Worst case (sorted input) |
|-----------|-----------------------|---------------------------|
| insert    | O(log n) | O(n) |
| search    | O(log n) | O(n) |
| delete    | O(log n) | O(n) |
| in-order  | O(n)     | O(n) |
| height    | O(n)     | O(n) |

All three main operations cost O(h). A random tree has h around log n,
but inserting already-sorted words makes a straight line, so h = n.

## Empirical check

`benchmark.py` inserts the same words in random order and in sorted order.
Sample output from our run:

```
     n |   order | height | insert (s)
  1000 |  random |     22 |     0.0007
  1000 |  sorted |   1000 |     0.0160
  4000 |  random |     37 |     0.0036
  4000 |  sorted |   4000 |     0.2544
```

Random height grows slowly (about log n), while sorted height equals n and the
insert time grows roughly with n squared (4x more words -> about 16x more time).

## Design notes

- No `dict`, `set`, `sort()` or `heapq` in the tree. Only plain lists are used as a
  stack/queue in the traversals.
- Words are lowercased, so "Apple" and "apple" count as the same word (no duplicates).
- Insert, search and delete use loops instead of recursion, so a 5000-word sorted
  tree doesn't hit Python's recursion limit.
- Delete handles 3 cases: leaf, one child, two children (replace with in-order successor).

## Demo plan (Week 15)

1. Load `words.txt`, show the tree and print in-order (alphabetical).
2. Search a word that exists and one that doesn't.
3. Delete a leaf, a node with one child, and the root.
4. **Edge cases:** delete from an empty tree; insert a duplicate.
5. Worst case: insert `a, b, c, d, e, f...` in order and watch the tree turn into a line; run `benchmark.py` to compare heights.

## Team

| Member | Contribution |
|--------|--------------|
| (name) | BST core: insert/search/delete |
| (name) | GUI / visualizer |
| (name) | Unit tests + edge cases |
| (name) | Benchmark + complexity analysis |
| (name) | Slides + README |
