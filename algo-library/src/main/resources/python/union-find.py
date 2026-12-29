class Solution:  # @4 把解法和辅助方法放在同一类中。
    def countComponents(self, n: int, edges: list[list[int]]) -> int:  # @5
        parent, size = [0] * n, [0] * n  # @6
        for i in range(n):  # @7
            parent[i] = i  # @8
            size[i] = 1  # @9
        groups = n  # @11
        for e in edges:  # @12
            a = self.find(parent, e[0])  # @13
            b = self.find(parent, e[1])  # @14
            if a == b:  # @15
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            if size[a] < size[b]:  # @16
                tmp, a = a, b  # @17
                b = tmp  # @- 把右侧计算结果保存到 b。
            parent[b] = a  # @19
            size[a] += size[b]  # @20
            groups -= 1  # @21
        return groups  # @23

    def find(self, parent: list[int], x: int) -> int:  # @26
        while parent[x] != x:  # @27
            x = parent[x]  # @28
        return x  # @30
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 2, '每条边需要 2 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    return s.countComponents(n, e)
