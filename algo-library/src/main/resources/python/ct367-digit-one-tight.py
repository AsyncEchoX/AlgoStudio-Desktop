class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countDigitOne(self, n: int) -> int:  # @5
        text = str(n)  # @6
        smaller = 0  # @7
        ones = 0  # @8
        exact = 0  # @9
        for ch in text:  # @10
            d = int(ch)  # @11
            ones = ones * 10 + smaller + exact * d  # @12
            if d > 1:  # @13
                ones += 1  # @14
            smaller = smaller * 10 + d  # @16
            if d == 1:  # @17
                exact += 1  # @18
        return ones + exact  # @21
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.countDigitOne(n)
