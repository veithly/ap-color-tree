"""Produce and verify two-coloring certificates for small sets of integers."""
from collections import deque


def _points(seq):
    seq = list(seq)
    if any(type(x) is not int for x in seq):
        raise TypeError("points must be integers")
    return sorted(set(seq))


def solve(values):
    """Return a binary coloring or a split tree; indices use sorted distinct points."""
    a = _points(values)
    if not a:
        return {"colors": []}
    n = len(a)
    pos = dict(zip(a, range(n)))
    adj = [[] for _ in a]
    for i, x in enumerate(a):
        for j in range(i + 1, n):
            k = pos.get(2 * a[j] - x)
            if k is None:
                continue
            adj[i].append((j, k))
            adj[j].append((i, k))
            adj[k].append((i, j))

    def search(c, idx, bit):
        todo = [(idx, bit)]
        while todo:
            i, b = todo.pop()
            if c[i] >= 0:
                if c[i] != b:
                    return None
                continue
            c[i] = b
            for j, k in adj[i]:
                if c[j] == b:
                    todo.append((k, 1 - b))
                elif c[k] == b:
                    todo.append((j, 1 - b))
        if -1 not in c:
            return {"colors": c}
        def score(i):
            return len(adj[i]) + 5 * sum((c[j] < 0) != (c[k] < 0) for j, k in adj[i])
        i = max((j for j in range(n) if c[j] < 0), key=score)
        left = search(c.copy(), i, 0)
        if isinstance(left, dict):
            return left
        right = search(c, i, 1)
        if isinstance(right, dict):
            return right
        return [i, left, right]

    root = max(range(n), key=lambda i: len(adj[i]))
    tree = search([-1] * n, root, 0)
    return tree if isinstance(tree, dict) else {"root": root, "tree": tree}


def verify(values, cert):
    """Check a certificate independently, deriving edges by unordered pair completion."""
    a = _points(values)
    n = len(a)
    if type(cert) is not dict:
        return False
    if set(cert) == {"colors"}:
        col = cert["colors"]
        if type(col) is not list or len(col) != n:
            return False
        if any(type(b) is not int or b not in (0, 1) for b in col):
            return False
        table = dict(zip(a, col))
        return not any(table[x] == table[z] == table.get((x+z)//2)
                       for i, x in enumerate(a) for z in a[i+1:] if (x+z) % 2 == 0)
    if set(cert) != {"root", "tree"}:
        return False
    keys = set(a)

    def replay(assigned, i, bit, tree):
        if type(i) is not int or not 0 <= i < n or a[i] in assigned:
            return False
        todo = deque([(a[i], bit)])
        while todo:
            v, b = todo.popleft()
            if v in assigned:
                if assigned[v] != b:
                    return tree is None
                continue
            for u, c in assigned.items():
                if c != b:
                    continue
                candidates = [2*u-v, 2*v-u]
                if (u+v) % 2 == 0:
                    candidates.append((u+v)//2)
                for w in candidates:
                    if w in keys:
                        if assigned.get(w) == b:
                            return tree is None
                        if w not in assigned:
                            todo.append((w, 1-b))
            assigned[v] = b
        if type(tree) is not list or len(tree) != 3:
            return False
        j, zero, one = tree
        return replay(assigned.copy(), j, 0, zero) and replay(assigned, j, 1, one)

    # Global complement is a bijection between the two possible root choices.
    return replay({}, cert["root"], 0, cert["tree"])
