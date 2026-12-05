import sys
from collections import deque


class TwoSAT:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(2 * n)]
        self.gr = [[] for _ in range(2 * n)]

    def add_implication(self, u, v):
        self.g[u].append(v)
        self.gr[v].append(u)

    def add_clause(self, a, b):
        # (a or b)  <=>  (not a -> b) and (not b -> a)
        self.add_implication(a ^ 1, b)
        self.add_implication(b ^ 1, a)

    def add_unit(self, lit):
        self.add_clause(lit, lit)

    def satisfiable(self):
        n = self.n
        V = 2 * n
        visited = [False] * V
        order = []

        # first pass
        def dfs1(v):
            visited[v] = True
            for u in self.g[v]:
                if not visited[u]:
                    dfs1(u)
            order.append(v)

        for i in range(V):
            if not visited[i]:
                dfs1(i)

        comp = [-1] * V
        cur = 0

        def dfs2(v, cl):
            comp[v] = cl
            for u in self.gr[v]:
                if comp[u] == -1:
                    dfs2(u, cl)

        for v in reversed(order):
            if comp[v] == -1:
                dfs2(v, cur)
                cur += 1

        for i in range(n):
            if comp[2 * i] == comp[2 * i + 1]:
                return False
        return True


# -------------------------------------------------------------

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    color = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            color[i][j] = int(next(it))

    value = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            value[i][j] = int(next(it))

    # ---------- 1. find all duplicate pairs (conflicts) ----------
    row_conflicts = []          # list of ((i,j), (i,j))
    col_conflicts = []
    row_cnt = [0] * n
    col_cnt = [0] * n
    impossible = False

    # rows
    for i in range(n):
        d = {}
        for j in range(n):
            c = color[i][j]
            d.setdefault(c, []).append((i, j))
        for lst in d.values():
            if len(lst) > 2:
                impossible = True
                break
            if len(lst) == 2:
                row_conflicts.append((lst[0], lst[1]))
                row_cnt[i] += 1
        if impossible:
            break
    if not impossible:
        for c in row_cnt:
            if c > 1:
                impossible = True
                break

    # columns
    if not impossible:
        for j in range(n):
            d = {}
            for i in range(n):
                c = color[i][j]
                d.setdefault(c, []).append((i, j))
            for lst in d.values():
                if len(lst) > 2:
                    impossible = True
                    break
                if len(lst) == 2:
                    col_conflicts.append((lst[0], lst[1]))
                    col_cnt[j] += 1
            if impossible:
                break
        if not impossible:
            for c in col_cnt:
                if c > 1:
                    impossible = True
                    break

    if impossible:
        print("No")
        return

    # ---------- 2. build conflict graph (cells as vertices) ----------
    cells = set()
    for a, b in row_conflicts:
        cells.add(a)
        cells.add(b)
    for a, b in col_conflicts:
        cells.add(a)
        cells.add(b)

    cell_id = {}
    for idx, pos in enumerate(cells):
        cell_id[pos] = idx
    m = len(cells)

    cell_row = [0] * m
    cell_col = [0] * m
    cell_val = [0] * m
    for (i, j), idx in cell_id.items():
        cell_row[idx] = i
        cell_col[idx] = j
        cell_val[idx] = value[i][j]

    adj = [[] for _ in range(m)]
    for a, b in row_conflicts:
        u = cell_id[a]
        v = cell_id[b]
        adj[u].append(v)
        adj[v].append(u)
    for a, b in col_conflicts:
        u = cell_id[a]
        v = cell_id[b]
        adj[u].append(v)
        adj[v].append(u)

    # ---------- 3. find connected components and bipartite colouring ----------
    visited = [False] * m
    comp_id = [-1] * m
    comp_par = [-1] * m
    comps = []      # list of (list_par0, list_par1)
    comp_max0 = []
    comp_max1 = []

    comp_index = 0
    for start in range(m):
        if visited[start]:
            continue
        q = deque([start])
        visited[start] = True
        comp_id[start] = comp_index
        comp_par[start] = 0
        nodes = [start]
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    comp_id[v] = comp_index
                    comp_par[v] = comp_par[u] ^ 1
                    q.append(v)
                    nodes.append(v)

        par0 = [v for v in nodes if comp_par[v] == 0]
        par1 = [v for v in nodes if comp_par[v] == 1]
        comps.append((par0, par1))
        max0 = max(cell_val[v] for v in par0) if par0 else -1
        max1 = max(cell_val[v] for v in par1) if par1 else -1
        comp_max0.append(max0)
        comp_max1.append(max1)
        comp_index += 1

    num_comps = comp_index

    # ---------- 4. precompute for each row/column the list of (comp, parity) ----------
    row_info = [[] for _ in range(n)]
    col_info = [[] for _ in range(n)]
    for v in range(m):
        i = cell_row[v]
        j = cell_col[v]
        cid = comp_id[v]
        p = comp_par[v]
        row_info[i].append((cid, p))
        col_info[j].append((cid, p))

    # ---------- 5. collect all possible values for binary search ----------
    vals = sorted(set(cell_val))
    if 0 not in vals:
        vals = [0] + vals

    # ---------- 6. decision procedure for a given X ----------
    def feasible(X: int) -> bool:
        # valid parities
        valid0 = [cm0 <= X for cm0 in comp_max0]
        valid1 = [cm1 <= X for cm1 in comp_max1]
        for c in range(num_comps):
            if not (valid0[c] or valid1[c]):
                return False

        # forced components (exactly one valid parity)
        forced = {}
        for c in range(num_comps):
            if valid0[c] and not valid1[c]:
                forced[c] = 0
            elif not valid0[c] and valid1[c]:
                forced[c] = 1

        # free components (both valid)
        free_comp_to_var = {}
        for c in range(num_comps):
            if valid0[c] and valid1[c]:
                free_comp_to_var[c] = len(free_comp_to_var)

        # helper to get literal for free component (parity 0 -> ¬x, parity 1 -> x)
        def lit(comp, parity):
            var = free_comp_to_var[comp]
            if parity == 1:
                return 2 * var        # x
            else:
                return 2 * var + 1    # ¬x

        # we will collect all clauses (pairs of literals)
        clauses = []
        next_var = len(free_comp_to_var)   # number of free components

        # process rows
        for i in range(n):
            forced_here = []
            free_here = []
            for c, p in row_info[i]:
                if c in forced:
                    if forced[c] == p:
                        forced_here.append((c, p))
                else:
                    if (p == 0 and valid0[c]) or (p == 1 and valid1[c]):
                        free_here.append((c, p))
            if len(forced_here) > 1:
                return False
            if forced_here:
                for c, p in free_here:
                    l = lit(c, p)
                    # unit clause (¬l)
                    clauses.append((l ^ 1, l ^ 1))
            else:
                if len(free_here) >= 2:
                    lit_list = [lit(c, p) for c, p in free_here]
                    k = len(lit_list)
                    aux = [next_var + i for i in range(k - 1)]
                    next_var += k - 1
                    # i = 0
                    clauses.append((lit_list[0] ^ 1, 2 * aux[0]))  # ¬l0 ∨ t0
                    # i = 1 ... k-2
                    for i in range(1, k - 1):
                        l = lit_list[i]
                        t = aux[i]
                        t_prev = aux[i - 1]
                        clauses.append((l ^ 1, 2 * t))               # ¬li ∨ ti
                        clauses.append((2 * t_prev + 1, 2 * t))      # ¬t_{i-1} ∨ ti
                        clauses.append((2 * t_prev + 1, l ^ 1))      # ¬t_{i-1} ∨ ¬li
                    # last literal
                    l_last = lit_list[-1]
                    t_last_prev = aux[-1]
                    clauses.append((2 * t_last_prev + 1, l_last ^ 1))  # ¬t_{last} ∨ ¬l_last

        for j in range(n):
            forced_here = []
            free_here = []
            for c, p in col_info[j]:
                if c in forced:
                    if forced[c] == p:
                        forced_here.append((c, p))
                else:
                    if (p == 0 and valid0[c]) or (p == 1 and valid1[c]):
                        free_here.append((c, p))
            if len(forced_here) > 1:
                return False
            if forced_here:
                for c, p in free_here:
                    l = lit(c, p)
                    clauses.append((l ^ 1, l ^ 1))
            else:
                if len(free_here) >= 2:
                    lit_list = [lit(c, p) for c, p in free_here]
                    k = len(lit_list)
                    aux = [next_var + i for i in range(k - 1)]
                    next_var += k - 1
                    clauses.append((lit_list[0] ^ 1, 2 * aux[0]))
                    for i in range(1, k - 1):
                        l = lit_list[i]
                        t = aux[i]
                        t_prev = aux[i - 1]
                        clauses.append((l ^ 1, 2 * t))
                        clauses.append((2 * t_prev + 1, 2 * t))
                        clauses.append((2 * t_prev + 1, l ^ 1))
                    l_last = lit_list[-1]
                    t_last_prev = aux[-1]
                    clauses.append((2 * t_last_prev + 1, l_last ^ 1))


        two_sat = TwoSAT(next_var)
        for a, b in clauses:
            two_sat.add_clause(a, b)
        return two_sat.satisfiable()

    lo, hi = 0, len(vals) - 1
    ans = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if feasible(vals[mid]):
            ans = vals[mid]
            hi = mid - 1
        else:
            lo = mid + 1

    if ans is None:
        print("No")
    else:
        print("Yes")
        print(ans)


# -------------------------------------------------------------
if __name__ == "__main__":
    solve()
