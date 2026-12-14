# 64-Maze Blitz: bidirectional BFS over a flat wall-padded grid.
# One signed distance array encodes both searches and the walls, so the
# inner loop is a single list lookup per neighbour.
# Reads the one file in /input/, writes /output/<id>.out; stdin/stdout fallback for local tests.
import os, sys

# byte -> cell code: '#' -> 1 (wall), everything else -> 0 (unvisited)
TAB = bytes(1 if i == 35 else 0 for i in range(256))


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    out = []
    append = out.append
    idx = 1
    for _ in range(t):
        rc = lines[idx].split()
        idx += 1
        r, c = int(rc[0]), int(rc[1])
        rows = lines[idx:idx + r]
        idx += r
        w = c + 2
        g = bytearray(b"#" * (w * (r + 2)))
        for i, row in enumerate(rows):
            o = (i + 1) * w + 1
            g[o:o + c] = row
        # d: 0 unvisited, 1 wall, >1 = dist-from-S + 2, <-1 = -(dist-from-E + 2)
        d = list(g.translate(TAB))
        joined = b"".join(rows)
        s = joined.find(b"S")
        e = joined.find(b"E")
        sp = (s // c + 1) * w + s % c + 1
        ep = (e // c + 1) * w + e % c + 1
        d[sp] = 2
        d[ep] = -2
        fa, fb = [sp], [ep]
        da = db = 0
        ans = -1
        # Expand the smaller frontier one level at a time. Any meeting found
        # while finishing a level is optimal: its length is <= da+db+1, and
        # every path that short would already have produced a meeting.
        while fa and fb:
            if len(fa) <= len(fb):
                nd = da + 3  # code for dist da+1
                nf = []
                ap = nf.append
                best = 0
                for x in fa:
                    for nb in (x - 1, x + 1, x - w, x + w):
                        v = d[nb]
                        if v == 0:
                            d[nb] = nd
                            ap(nb)
                        elif v < 0:
                            cand = da - v - 1
                            if not best or cand < best:
                                best = cand
                if best:
                    ans = best
                    break
                fa = nf
                da += 1
            else:
                nd = -db - 3
                nf = []
                ap = nf.append
                best = 0
                for x in fb:
                    for nb in (x - 1, x + 1, x - w, x + w):
                        v = d[nb]
                        if v == 0:
                            d[nb] = nd
                            ap(nb)
                        elif v > 1:
                            cand = db + v - 1
                            if not best or cand < best:
                                best = cand
                if best:
                    ans = best
                    break
                fb = nf
                db += 1
        append(str(ans))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
            f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
