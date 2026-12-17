import os
from array import array

TABLE = bytes(1 if i in (35, 10) else 0 for i in range(256))


def solve(maze):
    nl = maze.find(b"\n")
    if nl < 0:
        # Single row.
        w = len(maze)
        stride = w + 1
        data = maze + b"\n"
    else:
        w = nl
        stride = w + 1
        data = maze
        if not data.endswith(b"\n"):
            data += b"\n"
    s = data.find(83)
    e = data.find(69)
    if s < 0 or e < 0:
        return -1
    # Walls and newlines become 1, open cells 0.  The newline at each
    # row end acts as a wall, so left/right moves never wrap.
    grid = bytearray(data.translate(TABLE))
    n = len(grid)
    # Distance arrays for both searches; -1 = unreached.
    da = array("i", [-1]) * n
    db = array("i", [-1]) * n
    da[s] = 0
    db[e] = 0
    fa = [s]
    fb = [e]
    la = 0
    lb = 0
    st = stride
    g = grid
    while fa and fb:
        # Expand the smaller frontier by one level.
        if len(fa) <= len(fb):
            la += 1
            nf = []
            ap = nf.append
            for p in fa:
                q = p - 1
                if not grid[q] and da[q] < 0:
                    if db[q] >= 0:
                        return la + db[q]
                    da[q] = la
                    ap(q)
                q = p + 1
                if q < n and not grid[q] and da[q] < 0:
                    if db[q] >= 0:
                        return la + db[q]
                    da[q] = la
                    ap(q)
                q = p - st
                if q >= 0 and not grid[q] and da[q] < 0:
                    if db[q] >= 0:
                        return la + db[q]
                    da[q] = la
                    ap(q)
                q = p + st
                if q < n and not grid[q] and da[q] < 0:
                    if db[q] >= 0:
                        return la + db[q]
                    da[q] = la
                    ap(q)
            fa = nf
        else:
            lb += 1
            nf = []
            ap = nf.append
            for p in fb:
                q = p - 1
                if not grid[q] and db[q] < 0:
                    if da[q] >= 0:
                        return lb + da[q]
                    db[q] = lb
                    ap(q)
                q = p + 1
                if q < n and not grid[q] and db[q] < 0:
                    if da[q] >= 0:
                        return lb + da[q]
                    db[q] = lb
                    ap(q)
                q = p - st
                if q >= 0 and not grid[q] and db[q] < 0:
                    if da[q] >= 0:
                        return lb + da[q]
                    db[q] = lb
                    ap(q)
                q = p + st
                if q < n and not grid[q] and db[q] < 0:
                    if da[q] >= 0:
                        return lb + da[q]
                    db[q] = lb
                    ap(q)
            fb = nf
    return -1


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = f.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    answers = []
    if data:
        for maze in data.split(b"\n\n"):
            answers.append(str(solve(maze)))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers))
        if answers:
            f.write("\n")


main()
