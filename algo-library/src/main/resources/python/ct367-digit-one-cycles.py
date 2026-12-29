class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countDigitOne(self, n: int) -> int:  # @5
        place = 1  # @6
        total = 0  # @7
        while place <= n:  # @8
            high = n // place // 10  # @9
            current = n // place % 10  # @10
            low = n % place  # @11
            total += high * place  # @12
            if current == 1:  # @13
                total += low + 1  # @14
            if current > 1:  # @16
                total += place  # @17
            place *= 10  # @19
        return total  # @21
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 1000000000, "n 取值为 0 至 1000000000。")
    return s.countDigitOne(n)
