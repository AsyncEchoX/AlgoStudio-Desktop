class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mst(self, n: int, edges: list[list[int]]) -> int:  # @5 允许负边，断开时返回 None
        edges.sort(key=lambda e: e[2])  # @6 用边的第三项作为排序键，先考虑权值较小的边。
        parent, size = [0] * n, [0] * n  # @7
        for i in range(n):  # @8
            parent[i] = i  # @9
            size[i] = 1  # @10
        cost = 0  # @12
        chosen = 0  # @13
        for e in edges:  # @14
            if chosen == n - 1:  # @15
                break  # @- 结束当前循环，转到循环之后。
            a = self.find(parent, e[0])  # @16
            b = self.find(parent, e[1])  # @17
            if a == b:  # @18
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            if size[a] < size[b]:  # @19
                tmp, a = a, b  # @20
                b = tmp  # @- 把右侧计算结果保存到 b。
            parent[b] = a  # @22
            size[a] += size[b]  # @23
            cost += e[2]  # @24
            chosen += 1  # @25
        return cost if chosen == n - 1 else None  # @27

    def find(self, parent: list[int], x: int) -> int:  # @30
        while x != parent[x]:  # @31
            parent[x] = parent[parent[x]]  # @32
            x = parent[x]  # @33
        return x  # @35
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 3, '每条边需要 3 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    cost = s.mst(n, e)
    return '图不连通' if cost is None else cost
