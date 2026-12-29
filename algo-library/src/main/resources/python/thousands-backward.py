class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def thousandSeparator(self, n: int) -> str:  # @5
        if n == 0:  # @6
            return "0"  # @7
        out = []  # @9
        count = 0  # @10
        while n > 0:  # @11
            out.append(chr(48 + n % 10))  # @12
            n = n // 10  # @13
            count += 1  # @14
            if count % 3 == 0 and n > 0:  # @15
                out.append('.')  # @16
        text = ''.join(out)  # @19
        return text[::-1]  # @20
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 2147483647, "n 取值为 0 至 2147483647。")
    return s.thousandSeparator(n)
