class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:  # @5
        inf = 2 * n  # @6
        dist = [0] * inf  # @7
        dist[:] = [inf] * inf  # @8
        dist[0] = dist[1] = 0  # @9
        for roundNo in range(1, inf):  # @10
            changed = False  # @11
            for color in range(2):  # @12
                edges = redEdges if color == 0 else blueEdges  # @13
                for e in edges:  # @14
                    src = 2 * e[0] + color  # @15
                    dst = 2 * e[1] + 1 - color  # @16
                    if dist[src] + 1 < dist[dst]:  # @17
                        dist[dst] = dist[src] + 1  # @18
                        changed = True  # @19
            if not changed:  # @23
                break  # @24
        answer = [0] * n  # @27
        for v in range(n):  # @28
            best = min(dist[2 * v], dist[2 * v + 1])  # @29
            answer[v] = -1 if best == inf else best  # @30
        return answer  # @32
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 12)
    red, blue = data.grid(), data.grid()
    for edges in (red, blue):
        data.check(len(edges) <= 24, "每种颜色至多 24 条边。")
        for e in edges:
            data.check(len(e) == 2, "每条边需要两个端点。")
            for v in e:
                data.range(v, 0, n - 1)
    return s.shortestAlternatingPaths(n, red, blue)
