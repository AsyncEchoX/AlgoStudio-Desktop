class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def toHex(self, num: int) -> str:  # @5
        if num == 0:  # @6
            return "0"  # @7
        value = num  # @9
        if value < 0:  # @10
            value += 4294967296  # @11
        digits = "0123456789abcdef"  # @13
        out = []  # @14
        while value > 0:  # @15
            idx = value % 16  # @16
            out.append(digits[idx])  # @17
            value = value // 16  # @18
        return ''.join(out)[::-1]  # @20
# %%
def solve(data, s):
    num = data.num()
    data.check(-2147483648 <= num and num <= 2147483647, "num 取值为 -2147483648 至 2147483647。")
    return s.toHex(num)
