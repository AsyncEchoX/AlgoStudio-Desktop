class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def cubeRoot(self, x: float) -> float:  # @5
        if x == 0.0:  # @6
            return 0.0  # @7
        value = abs(x)  # @9
        guess = max(1.0, value)  # @10
        for i in range(150):  # @11
            nextValue = (2.0 * guess + value / (guess * guess)) / 3.0  # @12
            if abs(guess - nextValue) < 1e-13:  # @13
                guess = nextValue  # @14
                break  # @15
            guess = nextValue  # @17
        return -guess if x < 0.0 else guess  # @19
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", token), "请填写十进制实数。")
    x = float(token)
    data.check(-1000000000.0 <= x and x <= 1000000000.0, "输入应为绝对值不超过十亿的有限实数。")
    ansOut=s.cubeRoot(x)
    return f"{0.0 if abs(ansOut)<=0.0000005 else ansOut:.6f}"
