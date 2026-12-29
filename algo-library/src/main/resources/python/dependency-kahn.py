from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hasCycle(self, n: int, edges: list[list[int]]) -> bool:  # @5
        adj = []  # @6
        for i in range(n):  # @7
            adj.append([])  # @8
        degree = [0] * n  # @10
        for edge in edges:  # @11
            adj[edge[0]].append(edge[1])  # @12
            degree[edge[1]] += 1  # @13
        queue = deque()  # @15
        for i in range(n):  # @16
            if degree[i] == 0:  # @17
                queue.append(i)  # @18
        done = 0  # @21
        while len(queue) > 0:  # @22
            u = queue[0]  # @23
            queue.popleft()  # @24
            done += 1  # @25
            for v in adj[u]:  # @26
                degree[v] -= 1  # @27
                if degree[v] == 0:  # @28
                    queue.append(v)  # @29
        return done < n  # @33
# %%
def solve(data, s):
    n = data.num()
    edges = data.grid()
    data.check(1 <= n and n <= 30, "n 取值为 1 至 30。")
    data.check(len(edges) <= 64, "依赖边最多 64 条。")
    for edge in edges:
        data.check(len(edge) == 2 and (0 <= edge[0] and edge[0] < n) and (0 <= edge[1] and edge[1] < n), "每条边包含两个有效编号。")
    return s.hasCycle(n, edges)
