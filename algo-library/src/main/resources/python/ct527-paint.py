from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:  # @5
        adj = []  # @6
        for i in range(0, n + 1):  # @7
            adj.append([])  # @8
        for e in dislikes:  # @10
            adj[e[0]].append(e[1])  # @11
            adj[e[1]].append(e[0])  # @12
        color = [0] * (n + 1)  # @14
        q = deque()  # @15
        for root in range(1, n + 1):  # @16
            if color[root] == 0:  # @17
                color[root] = 1  # @18
                q.append(root)  # @19
                while q:  # @20
                    u = q.popleft()  # @21
                    for v in adj[u]:  # @22
                        if color[v] == color[u]:  # @23
                            return False  # @24
                        if color[v] == 0:  # @26
                            color[v] = -color[u]  # @27
                            q.append(v)  # @28
        return True  # @34
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    a = data.grid()
    data.check(len(a) <= 40, "至多 40 对。")
    pairs = set()
    for e in a:
        data.check(len(e) == 2 and 1 <= e[0] < e[1] <= n, "需要两个递增的有效编号。")
        data.check(tuple(e) not in pairs, "关系不能重复。")
        pairs.add(tuple(e))
    return s.possibleBipartition(n, a)
