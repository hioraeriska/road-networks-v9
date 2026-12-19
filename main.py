from gc import disable
disable()
from os import environ, listdir, _exit
from _json import make_scanner
from _heapq import heappush, heappop

INF = 1 << 62


class _Ctx:
    pass


_ctx = _Ctx()
_ctx.object_hook = None
_ctx.parse_int = int
_ctx.parse_float = float
_ctx.parse_constant = int
_ctx.strict = True
_ctx.object_pairs_hook = None
_ctx.memo = {}
_scan = make_scanner(_ctx)
_tbl = str.maketrans(" \n", ",,")


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = ""
    for entry in listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(in_dir + "/" + name, "rb") as fh:
        raw = fh.read()
    a = _scan("[" + raw.decode().translate(_tbl).rstrip(",") + "]", 0)[0]
    out = []
    p = 1
    for _ in range(a[0]):
        n, m, s = a[p], a[p + 1], a[p + 2]
        p += 3
        hubs = a[p:p + s]
        p += s
        if m == 0:
            out.append(f"{len(set(hubs))} 0")
            continue
        us = a[p:p + 3 * m:3]
        vs = a[p + 1:p + 3 * m:3]
        ws = a[p + 2:p + 3 * m:3]
        p += 3 * m
        sample_max = max(ws[::64]) if m > 4096 else max(ws)
        mx = max(ws) if sample_max <= 256 else sample_max
        adj = [[] for _ in range(n)]
        if m > 8 * n * n:
            mat = [[INF] * n for _ in range(n)]
            for u, v, w in zip(us, vs, ws):
                row = mat[u]
                if w < row[v]:
                    row[v] = w
            for i in range(n):
                lst = adj[i]
                for v, w in enumerate(mat[i]):
                    if w < INF:
                        lst.append(w)
                        lst.append(v)
        else:
            for u, w, v in zip(us, ws, vs):
                lst = adj[u]
                lst.append(w)
                lst.append(v)
        dist = [INF] * n
        cnt = 0
        tot = 0
        if mx == 0:
            stack = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    stack.append(h)
            while stack:
                u = stack.pop()
                cnt += 1
                lst = adj[u]
                for i in range(1, len(lst), 2):
                    v = lst[i]
                    if dist[v]:
                        dist[v] = 0
                        stack.append(v)
            out.append(f"{cnt} 0")
            continue
        if mx <= 64:
            size = mx + 1
            buckets = [[] for _ in range(size)]
            done = bytearray(n)
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
            cur = 0
            ci = 0
            queued = len(buckets[0])
            while queued:
                bucket = buckets[ci]
                while bucket:
                    u = bucket.pop()
                    queued -= 1
                    if done[u] or dist[u] != cur:
                        continue
                    done[u] = 1
                    cnt += 1
                    tot += cur
                    lst = adj[u]
                    for i in range(0, len(lst), 2):
                        w = lst[i]
                        nd = cur + w
                        v = lst[i + 1]
                        if nd < dist[v]:
                            dist[v] = nd
                            bi = ci + w
                            if bi >= size:
                                bi -= size
                            buckets[bi].append(v)
                            queued += 1
                cur += 1
                ci += 1
                if ci == size:
                    ci = 0
            out.append(f"{cnt} {tot}")
            continue
        if mx <= 256:
            buckets = {0: []}
            heap = [0]
            done = bytearray(n)
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
            while heap:
                cur = heappop(heap)
                bucket = buckets.pop(cur, None)
                if bucket is None:
                    continue
                while bucket:
                    u = bucket.pop()
                    if done[u] or dist[u] != cur:
                        continue
                    done[u] = 1
                    cnt += 1
                    tot += cur
                    lst = adj[u]
                    for i in range(0, len(lst), 2):
                        nd = cur + lst[i]
                        v = lst[i + 1]
                        if nd < dist[v]:
                            dist[v] = nd
                            nxt = buckets.get(nd)
                            if nxt is None:
                                buckets[nd] = [v]
                                heappush(heap, nd)
                            else:
                                nxt.append(v)
            out.append(f"{cnt} {tot}")
            continue
        heap = []
        push = heappush
        pop = heappop
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                push(heap, h)
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            cnt += 1
            tot += d
            if cnt == n:
                break
            lst = adj[u]
            for i in range(0, len(lst), 2):
                nd = d + lst[i]
                v = lst[i + 1]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{cnt} {tot}")
    with open(out_dir + "/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(out) + "\n")
    _exit(0)


main()
