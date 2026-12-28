class Solution:  # @4 把解法和辅助方法放在同一类中。
    def compress(self, parent: list[int], queries: list[int]) -> list[list[int]]:  # @5
        roots = []  # @6
        for x in queries:  # @7
            roots.append(self.find(parent, x))  # @8
        return [roots, list(parent)]  # @10

    def find(self, parent: list[int], x: int) -> int:  # @13
        if parent[x] == x:  # @14
            return x  # @15
        root = self.find(parent, parent[x])  # @17
        parent[x] = root  # @18
        return root  # @19
# %%
def solve(data, s):
    parent = data.ints()
    q = data.ints()
    data.check(len(parent) <= 32 and len(q) <= 40, '最多 32 个节点和 40 次查找')
    for p in parent:
        data.range(p, 0, len(parent) - 1)
    for x in q:
        data.range(x, 0, len(parent) - 1)
    for i in range(len(parent)):
        p = i
        k = 0
        while k < len(parent) and parent[p] != p:
            p = parent[p]
            k += 1
        data.check(p == parent[p], '父下标中存在非自指环，请提供森林')
    return s.compress(parent, q)
