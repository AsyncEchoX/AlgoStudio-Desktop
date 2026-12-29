class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fib(self, n: int) -> int:  # @5
        a = 0  # @6
        b = 1  # @7
        for i in range(n):  # @8
            nxt = a + b  # @9
            a = b  # @10
            b = nxt  # @11
        return a  # @13
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 30, "n 取值为 0 至 30。")
    return s.fib(n)
