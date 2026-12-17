import os

GOAL = "123456780"
NB = ((1, 3), (0, 2, 4), (1, 5), (0, 4, 6), (1, 3, 5, 7), (2, 4, 8), (3, 7), (4, 6, 8), (5, 7))


def expand(frontier, mine, other):
    nxt = []
    for s in frontier:
        d = mine[s] + 1
        z = s.index("0")
        for j in NB[z]:
            l = list(s)
            l[z] = l[j]
            l[j] = "0"
            t = "".join(l)
            if t in other:
                return d + other[t]
            if t not in mine:
                mine[t] = d
                nxt.append(t)
    frontier[:] = nxt
    return -1


def solve(s):
    if s == GOAL:
        return 0
    da = {s: 0}
    db = {GOAL: 0}
    fa = [s]
    fb = [GOAL]
    while True:
        if len(fa) <= len(fb):
            r = expand(fa, da, db)
        else:
            r = expand(fb, db, da)
        if r >= 0:
            return r


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(ind) if f.endswith(".in")][0]
    with open(os.path.join(ind, name)) as f:
        lines = f.read().split("\n")
    t = int(lines[0])
    res = [str(solve("".join(lines[1 + i].split()))) for i in range(t)]
    with open(os.path.join(outd, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(res) + "\n")


main()
