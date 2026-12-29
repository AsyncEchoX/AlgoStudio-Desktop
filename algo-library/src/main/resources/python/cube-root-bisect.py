class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def cubeRoot(self, x: float) -> float:  # @5
        value = abs(x)  # @6
        low = 0.0  # @7
        high = max(1.0, value)  # @8
        for i in range(96):  # @9
            mid = (low + high) / 2.0  # @10
            if mid * mid * mid < value:  # @11
                low = mid  # @12
            else:  # @13
                high = mid  # @14
            if high - low < 1e-13:  # @16
                break  # @17
        result = (low + high) / 2.0  # @20
        return -result if x < 0.0 else result  # @21
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token), "请填写十进制实数。")
    x = float(token)
    data.check(-1000000000.0 <= x and x <= 1000000000.0, "输入应为绝对值不超过十亿的有限实数。")
    ansOut=s.cubeRoot(x)
    return f"{0.0 if abs(ansOut)<=0.0000005 else ansOut:.6f}"
