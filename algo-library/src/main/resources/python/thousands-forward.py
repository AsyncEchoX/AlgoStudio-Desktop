class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def thousandSeparator(self, n: int) -> str:  # @5
        digits = str(n)  # @6
        out = []  # @7
        for i in range(len(digits)):  # @8
            if i > 0 and (len(digits) - i) % 3 == 0:  # @9
                out.append('.')  # @10
            out.append(digits[i])  # @12
        return ''.join(out)  # @14
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 2147483647, "n 取值为 0 至 2147483647。")
    return s.thousandSeparator(n)
