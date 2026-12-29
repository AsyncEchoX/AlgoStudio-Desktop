from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isBipartite(self, graph: list[list[int]]) -> bool:  # @5
        color = [0] * (len(graph))  # @6
        queue = deque()  # @7
        for start in range(len(graph)):  # @8
            if color[start] != 0:  # @9
                continue  # @10
            color[start] = 1  # @12
            queue.append(start)  # @13
            while len(queue) > 0:  # @14
                u = queue[0]  # @15
                queue.popleft()  # @16
                for v in graph[u]:  # @17
                    if color[v] == color[u]:  # @18
                        return False  # @19
                    if color[v] == 0:  # @21
                        color[v] = 3 - color[u]  # @22
                        queue.append(v)  # @23
        return True  # @28
# %%
def solve(data, s):
    rowText = data.line().strip()
    graph = [] if rowText == '[]' else [data.numbers(row) for row in rowText.replace('；', ';').split(';')]
    data.check(len(graph) <= 64 and all(0 <= len(row) <= 64 for row in graph), "每行最多 64 个整数，最多 64 行。")
    data.check(len(graph) <= 14, "最多 14 个顶点。")
    edgesIn = [[False] * (len(graph)) for _ in range(len(graph))]
    for iIn in range(len(graph)):
        for vIn in graph[iIn]:
            data.check((0 <= vIn and vIn < len(graph)) and vIn != iIn, "请检查邻居编号，不允许自环。")
            data.check(not edgesIn[iIn][vIn], "邻居不能重复。")
            edgesIn[iIn][vIn] = True
    for iIn in range(len(graph)):
        for vIn in graph[iIn]:
            data.check(edgesIn[vIn][iIn], "每条无向边都应出现在两端的邻接表中。")
    return s.isBipartite(graph)
