from queue import Queue

MOD = 10**9 + 7


def maker(n, edges):
    arr = [[[], []] for i in range(n)]
    for i, j, k in edges:
        arr[i][0].append((j, k))
        arr[j][1].append((i, k))
    return arr


def product(ways):
    out = 1
    for i in ways:
        if i == 0:
            return 0
        out = (out * i) % MOD
    return out


def bfs(index, k, lst, values, ways):
    q = Queue()
    q.put(index)
    while not q.empty():
        curr = q.get()
        for nxt, r in lst[curr][0]:
            if values[nxt] is not None:
                if (values[curr] - values[nxt]) % k == r % k:
                    continue
                else:
                    ways[nxt] = 0
                    return
            else:
                values[nxt] = (values[curr] - r) % k
                ways[nxt] = 1
                q.put(nxt)
        for nxt, r in lst[curr][1]:
            if values[nxt] is not None:
                if (values[nxt] - values[curr]) % k == r % k:
                    continue
                else:
                    ways[nxt] = 0
                    return
            else:
                values[nxt] = (values[curr] + r) % k
                ways[nxt] = 1
                q.put(nxt)


def count_solutions(n, m, k, constraints):
    """
    n           : number of variables x0 ... x(n-1)
    m           : number of (i, j, r) entries at the start of constraints
    k           : the key
    constraints : one list of tuples. The first m entries are (i, j, r),
                  meaning xi - xj = r (mod k). The remaining entries
                  are (i, r), meaning xi = r (mod k).

    Return the number of solutions modulo MOD (0 if there are none).
    """
    lst = maker(n, constraints[:m])
    ways = [k] * n
    values = [None] * n

    for idx, r in constraints[m:]:
        r = r % k
        if values[idx] is not None:
            if values[idx] != r:
                return 0
        else:
            values[idx] = r
            ways[idx] = 1
            bfs(idx, k, lst, values, ways)

    for i in range(n):
        if values[i] is None:
            values[i] = 0
            ways[i] = k
            bfs(i, k, lst, values, ways)

    return product(ways)
