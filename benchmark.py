"""
benchmark.py - the "tiny empirical check".

Compares inserting the SAME words in random order vs sorted order,
for a few sizes. Prints tree height and time so we can see O(log n)
vs O(n) behaviour.

Run:  python benchmark.py
"""
import random
import time
from bst import BST


def run(words):
    t = BST()
    start = time.perf_counter()
    for w in words:
        t.insert(w)
    insert_time = time.perf_counter() - start

    start = time.perf_counter()
    for w in words:
        t.search(w)
    search_time = time.perf_counter() - start
    return t.height(), insert_time, search_time


def main():
    random.seed(1)
    print(f"{'n':>6} | {'order':>7} | {'height':>6} | {'insert (s)':>10} | {'search all (s)':>14}")
    print("-" * 58)
    for n in [250, 500, 1000, 2000, 4000]:
        # zero-padded so alphabetical order == numeric order (already sorted)
        in_order = ["word%06d" % i for i in range(n)]
        shuffled = in_order[:]
        random.shuffle(shuffled)

        for name, words in [("random", shuffled), ("sorted", in_order)]:
            h, ti, ts = run(words)
            print(f"{n:>6} | {name:>7} | {h:>6} | {ti:>10.4f} | {ts:>14.4f}")


if __name__ == "__main__":
    main()
