class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverse(self, x: int) -> int:  # @5
        text = str(x)  # @6
        value = 0  # @7
        for i in range(len(text) - 1, -1, -1):  # @8
            if text[i] == '-':  # @9
                value = -value  # @10
            else:  # @11
                value = value * 10 + int(text[i])  # @12
        if value < -2147483648 or value > 2147483647:  # @15
            return 0  # @16
        return value  # @18
# %%
def solve(data, s):
    x = data.num()
    return s.reverse(x)
