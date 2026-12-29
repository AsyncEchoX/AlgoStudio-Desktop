class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def add(self, a: int, b: int) -> int:  # @5
        mask = 4294967295  # @6
        result = a & mask  # @7
        carry = b & mask  # @8
        while carry != 0:  # @9
            nextCarry = ((result & carry) << 1) & mask  # @10
            result = result ^ carry  # @11
            carry = nextCarry  # @12
        if result > 2147483647:  # @14
            return ~(result ^ mask)  # @15
        return result  # @17
# %%
def solve(data, s):
    a = data.num()
    b = data.num()
    data.check(-2147483648 <= a and a <= 2147483647, "a 取值为 -2147483648 至 2147483647。")
    data.check(-2147483648 <= b and b <= 2147483647, "b 取值为 -2147483648 至 2147483647。")
    return s.add(a, b)
