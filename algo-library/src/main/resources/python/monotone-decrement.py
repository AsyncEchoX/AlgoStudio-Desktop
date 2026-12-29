class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def monotoneIncreasingDigits(self, n: int) -> int:  # @5
        text = str(n)  # @6
        digits = list(text)  # @7
        mark = len(digits)  # @8
        for i in range(len(digits) - 1, 0, -1):  # @9
            if digits[i - 1] > digits[i]:  # @10
                digits[i - 1] = chr(ord(digits[i - 1]) - 1)  # @11
                mark = i  # @12
        for i in range(mark, len(digits)):  # @15
            digits[i] = '9'  # @16
        return int(''.join(digits))  # @18
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.monotoneIncreasingDigits(n)
