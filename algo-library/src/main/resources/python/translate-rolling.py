class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def translateNum(self, num: int) -> int:  # @5
        prev = 1  # @6
        current = 1  # @7
        while num >= 10:  # @8
            pair = num % 100  # @9
            ways = current  # @10
            if 10 <= pair and pair <= 25:  # @11
                ways += prev  # @12
            prev = current  # @14
            current = ways  # @15
            num = num // 10  # @16
        return current  # @18
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 2147483647, "num 取值为 0 至 2147483647。")
    return s.translateNum(num)
