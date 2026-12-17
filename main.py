# Exact fewest moves for 3x3 sliding-tile boards (goal 1 2 3 / 4 5 6 / 7 8 0).
#
# Method: one breadth-first search from the goal out to radius RB, shared by every
# board of the test (exact distances of all boards within RB moves), then for each
# board an IDA* search toward that ball. A node inside the ball has its exact
# distance; a node outside has distance >= RB + 1 and >= its Manhattan distance,
# so max(Manhattan, RB + 1) is an admissible estimate. The bound starts at a lower
# bound with the answer's parity and rises by 2 (every path from a board to the
# goal has the same parity), so the first bound that succeeds is the answer.
#
# A board is packed into one int: the tile in cell i sits at bits 4i..4i+3 and the
# blank cell holds 0. Moving the blank from z to j slides tile v = key >> 4j & 15:
# new key = key + v * (16**z - 16**j).
import os

RB = 15


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(ind))
    ins = [f for f in names if f.endswith(".in")]
    name = ins[0] if ins else names[0]
    with open(os.path.join(ind, name)) as f:
        lines = f.read().split("\n")
    t = int(lines[0])

    # MV[z]: moves of the blank from cell z, as (j, shift 4j, multiplier 16**z - 16**j)
    MV = []
    for z in range(9):
        r, c = divmod(z, 3)
        ms = []
        for j in ((z - 3) if r > 0 else -1, (z + 3) if r < 2 else -1,
                  (z - 1) if c > 0 else -1, (z + 1) if c < 2 else -1):
            if j >= 0:
                ms.append((j, 4 * j, (1 << (4 * z)) - (1 << (4 * j))))
        MV.append(tuple(ms))
    # MP[z * 10 + prev + 1]: the same moves without the one back to cell prev, each with
    # the change in Manhattan distance of tile v (index v) when it slides from j to z
    MP = [()] * 90
    for z in range(9):
        for p in range(-1, 9):
            mp = []
            for j, sj, m in MV[z]:
                if j != p:
                    dm = [0] * 9
                    for v in range(1, 9):
                        gr, gc = divmod(v - 1, 3)
                        dm[v] = (abs(z // 3 - gr) + abs(z % 3 - gc)) - (abs(j // 3 - gr) + abs(j % 3 - gc))
                    mp.append((j, sj, m, tuple(dm)))
            MP[z * 10 + p + 1] = tuple(mp)

    # the ball: exact distance of every board within RB moves of the goal
    goal = 0
    for i in range(8):
        goal |= (i + 1) << (4 * i)
    G = {goal: 0}
    # each layer is kept as 9 lists by blank cell, so a move's shift and
    # multiplier are fixed over a whole list
    layer = [[] for _ in range(9)]
    layer[8].append(goal)
    for d in range(1, RB + 1):
        nxt = [[] for _ in range(9)]
        for z in range(9):
            B = layer[z]
            if B:
                for j, sj, m in MV[z]:
                    out = nxt[j]
                    for s in B:
                        n = s + (s >> sj & 15) * m
                        if n not in G:
                            G[n] = d
                            out.append(n)
        layer = nxt
    R1 = RB + 1
    Gget = G.get

    def dfs(key, z, rem, md, prev):
        # True if some child (other than prev) reaches the goal in at most rem moves
        if rem < R1:
            # every board outside the ball needs more than rem moves
            for j, sj, m, dmt in MP[z * 10 + prev + 1]:
                e = Gget(key + (key >> sj & 15) * m)
                if e is not None and e <= rem:
                    return True
            return False
        r1 = rem - 1
        if r1 < R1:
            # children outside the ball can only succeed through a grandchild in it
            # (the lookup-only case above, inlined)
            for j, sj, m, dmt in MP[z * 10 + prev + 1]:
                v = key >> sj & 15
                n = key + v * m
                e = Gget(n)
                if e is not None:
                    if e <= rem:
                        return True
                    continue
                if md + dmt[v] <= rem:
                    for j2, sj2, m2, dmt2 in MP[j * 10 + z + 1]:
                        e = Gget(n + (n >> sj2 & 15) * m2)
                        if e is not None and e <= r1:
                            return True
            return False
        for j, sj, m, dmt in MP[z * 10 + prev + 1]:
            v = key >> sj & 15
            n = key + v * m
            e = Gget(n)
            if e is not None:
                if e <= rem:
                    return True
                continue
            nmd = md + dmt[v]
            if nmd <= rem and dfs(n, j, r1, nmd, z):
                return True
        return False

    memo = {}
    res = []
    for bi in range(t):
        row = lines[1 + bi]
        ans = memo.get(row)
        if ans is None:
            vals = row.split()
            key = 0
            z0 = 0
            md = 0
            for i in range(9):
                v = int(vals[i])
                if v:
                    key |= v << (4 * i)
                    md += abs(i // 3 - (v - 1) // 3) + abs(i % 3 - (v - 1) % 3)
                else:
                    z0 = i
            e = Gget(key)
            if e is not None:
                ans = str(e)
            else:
                b = md if md > R1 else R1
                if (b - md) & 1:
                    b += 1
                while not dfs(key, z0, b - 1, md, -1):
                    b += 2
                ans = str(b)
            memo[row] = ans
        res.append(ans)
    out = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(outd, out + ".out"), "w") as f:
        f.write("\n".join(res) + "\n")


main()
