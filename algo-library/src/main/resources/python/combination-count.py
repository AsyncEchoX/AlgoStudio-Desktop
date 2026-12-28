class Solution:  # @4 把解法和辅助方法放在同一类中。
    def combinationSum(self, a: list[int], target: int) -> list[list[int]]:  # @5
        ans = []  # @6
        path = []  # @7
        a.sort()  # @8
        self.choose(a, 0, target, path, ans)  # @9
        return ans  # @10

    def choose(self, a: list[int], i: int, rest: int, path: list[int], ans: list[list[int]]) -> None:  # @12
        if rest == 0:  # @13
            ans.append(list(path))  # @14
            return  # @15
        if i == len(a) or a[i] > rest:  # @17
            return  # @18
        size = len(path)  # @20
        maximum = rest // a[i]  # @21
        for k in range(maximum, -1, -1):  # @22
            for j in range(k):  # @23
                path.append(a[i])  # @24
            self.choose(a, i + 1, rest - k * a[i], path, ans)  # @26
            while len(path) > size:  # @27
                path.pop()  # @28
        return  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 6 and all(x > 0 for x in a) and len(set(a)) == len(a), '请输入至多 6 个互不相同的正数')
    return s.combinationSum(a, data.range(data.num(), 0, 12))
