class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isBipartite(self, graph: list[list[int]]) -> bool:  # @5
        color = [0] * (len(graph))  # @6
        for start in range(len(graph)):  # @7
            if color[start] == 0:  # @8
                ok = self.paint(graph, start, 1, color)  # @9
                if not ok:  # @10
                    return False  # @11
        return True  # @15

    def paint(self, graph: list[list[int]], u: int, need: int, color: list[int]) -> bool:  # @18
        if color[u] != 0:  # @19
            return color[u] == need  # @20
        color[u] = need  # @22
        for v in graph[u]:  # @23
            ok = self.paint(graph, v, 3 - need, color)  # @24
            if not ok:  # @25
                return False  # @26
        return True  # @29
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
