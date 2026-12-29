class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lexicalOrder(self, n: int) -> list[int]:  # @5
        ans = []  # @6
        for first in range(1, min(n, 9) + 1):  # @7
            self.visit(first, n, ans)  # @8
        return ans  # @10

    def visit(self, prefix: int, n: int, ans: list[int]) -> None:  # @13
        ans.append(prefix)  # @14
        for d in range(10):  # @15
            value = prefix * 10 + d  # @16
            if value > n:  # @17
                break  # @18
            self.visit(value, n, ans)  # @20
        return  # @22
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 160, "n 取值为 1 至 160。")
    return s.lexicalOrder(n)
