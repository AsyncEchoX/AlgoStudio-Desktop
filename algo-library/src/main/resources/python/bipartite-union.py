class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isBipartite(self, graph: list[list[int]]) -> bool:  # @5
        parent = [0] * (len(graph))  # @6
        size = [0] * (len(graph))  # @7
        for i in range(len(graph)):  # @8
            parent[i] = i  # @9
            size[i] = 1  # @10
        for u in range(len(graph)):  # @12
            for v in graph[u]:  # @13
                a = self.leader(parent, u)  # @14
                bRoot = self.leader(parent, v)  # @15
                if a == bRoot:  # @16
                    return False  # @17
                first = self.leader(parent, graph[u][0])  # @19
                if bRoot == first:  # @20
                    continue  # @21
                if size[first] >= size[bRoot]:  # @23
                    parent[bRoot] = first  # @24
                    size[first] += size[bRoot]  # @25
                else:  # @26
                    parent[first] = bRoot  # @27
                    size[bRoot] += size[first]  # @28
        return True  # @32

    def leader(self, parent: list[int], x: int) -> int:  # @35
        while parent[x] != x:  # @36
            parent[x] = parent[parent[x]]  # @37
            x = parent[x]  # @38
        return x  # @40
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
