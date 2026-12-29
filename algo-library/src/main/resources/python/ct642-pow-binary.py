class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def myPow(self, x: float, n: int) -> float:  # @5
        power = n  # @6
        if power < 0:  # @7
            x = 1.0 / x  # @8
            power = -power  # @9
        ans = 1.0  # @11
        while power > 0:  # @12
            if (power & 1) == 1:  # @13
                ans *= x  # @14
            power //= 2  # @16
            if power > 0:  # @17
                x *= x  # @18
        return ans  # @21
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token), "请填写十进制实数。")
    x = float(token)
    n = data.num()
    data.check((-100.0 <= x and x <= 100.0) and (x != 0.0 or n > 0), "底数范围为 −100 至 100，零底数要求正指数。")
    data.check(abs(x) == 1.0 or x == 0.0 or abs(x) >= 0.01 and (-100 <= n and n <= 100), "普通底数的绝对值至少 0.01，指数在 −100 到 100 之间。")
    return s.myPow(x, n)
