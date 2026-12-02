# Linear Data Structures in Python

Study how linear data structures store and process ordered data using Python 3.11 or later. Work through traced operations, runnable examples, and four practice problems with worked solutions.

- [Read the public guide and try the ring queue](https://chirag711.github.io/linear-data-structures-python/)
- [Read the complete notes on GitHub](lessons/linear-data-structures.md)
- [Browse the Python implementations](guides/linear_structures.py) and [tests](guides/test_linear_structures.py)

| Topic | What the guide explains |
| --- | --- |
| Lists and typed arrays | Random access, shifting, and amortized append |
| Singly, doubly, and circular linked lists | Head and tail updates, traversal, unlinking, and reversal |
| Stacks and queues | LIFO, FIFO, and the appropriate Python containers |
| Deques and ring buffers | Both-end operations, fixed capacity, and index wraparound |
| Worked problems | Bracket matching, linked-list reversal, queues made from stacks, and sliding-window maxima |

## Run locally

From the repository root:

~~~sh
python -m guides.linear_structures
python tools/check.py
~~~

The examples and tests use the Python standard library. To regenerate the Markdown notes and public site after editing content, run `python tools/build_site.py`.

GitHub Pages serves the static site from `docs/`.
