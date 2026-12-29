class Solution:  # @4 封装解法，每次处理一组独立输入。
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:  # @5
        inf = 100 * n + 1  # @6
        dist = [0] * (n + 1)  # @7
        dist[:] = [inf] * (n + 1)  # @8
        dist[k] = 0  # @9
        for r in range(1, n):  # @10
            changed = False  # @11
            for e in times:  # @12
                if dist[e[0]] + e[2] < dist[e[1]]:  # @13
                    dist[e[1]] = dist[e[0]] + e[2]  # @14
                    changed = True  # @15
            if changed == False:  # @18
                break  # @19
        latest = 0  # @22
        for i in range(1, n + 1):  # @23
            latest = max(latest, dist[i])  # @24
        return -1 if latest == inf else latest  # @26
# %%
def solve(data, s):
    h = data.ints()
    data.check(len(h) == 2, "首行需要节点数和源编号。")
    n = data.range(h[0], 1, 12)
    k = data.range(h[1], 1, n)
    a = data.grid()
    data.check(len(a) <= 36, "至多 36 条有向边。")
    seen = set()
    for e in a:
        data.check(len(e) == 3 and e[0] != e[1], "每条边需要两个不同端点和时间。")
        data.range(e[0], 1, n)
        data.range(e[1], 1, n)
        data.range(e[2], 0, 100)
        data.check(tuple(e[:2]) not in seen, "有向边不能重复。")
        seen.add(tuple(e[:2]))
    return s.networkDelayTime(a, n, k)
