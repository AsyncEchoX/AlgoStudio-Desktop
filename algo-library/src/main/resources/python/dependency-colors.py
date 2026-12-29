class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hasCycle(self, n: int, edges: list[list[int]]) -> bool:  # @5
        adj = []  # @6
        for i in range(n):  # @7
            adj.append([])  # @8
        for edge in edges:  # @10
            adj[edge[0]].append(edge[1])  # @11
        color = [0] * n  # @13
        for i in range(n):  # @14
            if color[i] == 0:  # @15
                found = self.visit(i, adj, color)  # @16
                if found:  # @17
                    return True  # @18
        return False  # @22

    def visit(self, u: int, adj: list[list[int]], color: list[int]) -> bool:  # @25
        color[u] = 1  # @26
        for v in adj[u]:  # @27
            if color[v] == 1:  # @28
                return True  # @29
            if color[v] == 0:  # @31
                found = self.visit(v, adj, color)  # @32
                if found:  # @33
                    return True  # @34
        color[u] = 2  # @38
        return False  # @39
# %%
def solve(data, s):
    n = data.num()
    edges = data.grid()
    data.check(1 <= n and n <= 30, "n 取值为 1 至 30。")
    data.check(len(edges) <= 64, "依赖边最多 64 条。")
    for edge in edges:
        data.check(len(edge) == 2 and (0 <= edge[0] and edge[0] < n) and (0 <= edge[1] and edge[1] < n), "每条边包含两个有效编号。")
    return s.hasCycle(n, edges)
