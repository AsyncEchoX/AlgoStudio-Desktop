class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def myPow(self, x: float, n: int) -> float:  # @5
        power = n  # @6
        if power < 0:  # @7
            x = 1.0 / x  # @8
            power = -power  # @9
        value = self.halfPower(x, power)  # @11
        return value  # @12

    def halfPower(self, base: float, power: int) -> float:  # @15
        if power == 0:  # @16
            return 1.0  # @17
        half = self.halfPower(base, power // 2)  # @19
        value = half * half  # @20
        if power % 2 == 1:  # @21
            value *= base  # @22
        return value  # @24
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token), "请填写十进制实数。")
    x = float(token)
    n = data.num()
    data.check((-100.0 <= x and x <= 100.0) and (x != 0.0 or n > 0), "底数范围为 −100 至 100，零底数要求正指数。")
    data.check(abs(x) == 1.0 or x == 0.0 or abs(x) >= 0.01 and (-100 <= n and n <= 100), "普通底数的绝对值至少 0.01，指数在 −100 到 100 之间。")
    return s.myPow(x, n)
