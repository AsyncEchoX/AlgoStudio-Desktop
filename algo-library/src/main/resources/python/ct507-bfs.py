from collections import deque  # @- 引入支持常数时间队首弹出的双端队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:  # @5
        inf = 2 * n  # @6
        dist = [0] * inf  # @7
        dist[:] = [inf] * inf  # @8
        dist[0] = dist[1] = 0  # @9
        adj = []  # @10
        for i in range(inf):  # @11
            adj.append([])  # @12
        for color in range(2):  # @14
            edges = redEdges if color == 0 else blueEdges  # @15
            for e in edges:  # @16
                src = 2 * e[0] + color  # @17
                dst = 2 * e[1] + 1 - color  # @18
                adj[src].append(dst)  # @19
        queue = deque()  # @22
        queue.append(0)  # @23
        queue.append(1)  # @24
        while queue:  # @25
            src = queue.popleft()  # @26
            for dst in adj[src]:  # @27
                if dist[dst] == inf:  # @28
                    dist[dst] = dist[src] + 1  # @29
                    queue.append(dst)  # @30
        answer = [0] * n  # @34
        for v in range(n):  # @35
            best = min(dist[2 * v], dist[2 * v + 1])  # @36
            answer[v] = -1 if best == inf else best  # @37
        return answer  # @39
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
