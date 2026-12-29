class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def add(self, a: int, b: int) -> int:  # @5
        mask = 4294967295  # @6
        x = a & mask  # @7
        y = b & mask  # @8
        base = x ^ y  # @9
        prop = base  # @10
        gen = x & y  # @11
        width = 1  # @12
        while width < 32:  # @13
            gen = gen | (prop & (gen << width))  # @14
            prop = prop & (prop << width)  # @15
            width = width << 1  # @16
        result = base ^ ((gen << 1) & mask)  # @18
        if result > 2147483647:  # @19
            return ~(result ^ mask)  # @20
        return result  # @22
# %%
def solve(data, s):
    a = data.num()
    b = data.num()
    data.check(-2147483648 <= a and a <= 2147483647, "a 取值为 -2147483648 至 2147483647。")
    data.check(-2147483648 <= b and b <= 2147483647, "b 取值为 -2147483648 至 2147483647。")
    return s.add(a, b)
