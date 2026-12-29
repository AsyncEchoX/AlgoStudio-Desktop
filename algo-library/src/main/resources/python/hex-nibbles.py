class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def toHex(self, num: int) -> str:  # @5
        digits = "0123456789abcdef"  # @6
        out = []  # @7
        for shift in range(28, -1, -4):  # @8
            part = (num >> shift) & 15  # @9
            if part != 0 or len(out) > 0 or shift == 0:  # @10
                out.append(digits[part])  # @11
        return ''.join(out)  # @14
# %%
def solve(data, s):
    num = data.num()
    data.check(-2147483648 <= num and num <= 2147483647, "num 取值为 -2147483648 至 2147483647。")
    return s.toHex(num)
