# ap-color-tree

A dependency-free Python 3.10+ producer and independent checker for binary
colorings avoiding monochromatic, nonconstant three-term progressions.

    >>> from ap_tree import solve, verify
    >>> a = list(range(8))
    >>> c = solve(a)
    >>> "colors" in c and verify(a, c)
    True
    >>> b = list(range(9))
    >>> t = solve(b)
    >>> "tree" in t and verify(b, t)
    True

Input is interpreted as a **set** of integers. A colors array uses increasing
order of distinct values. Otherwise the JSON-compatible result fixes the given
root index to color zero (complementary colorings are equivalent), and a node
is either null for a forced conflict, or a triple of a fresh index and its
zero/one subtrees. Equal colors at any two positions of a progression force
the third to be opposite. Search uses precomputed edges. Replay constructs
possible completions of each equal-color pair on demand; it never calls the
search algorithm. A tree with a missing branch is not a certificate.

Exact, exponential worst case, for small inputs. No resource isolation for
hostile input. Run tests with python3 -m unittest and python3 -m doctest README.md.
MIT licensed.
