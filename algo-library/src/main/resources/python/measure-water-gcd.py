class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canMeasureWater(self, a: int, b: int, target: int) -> bool:  # @5
        if target > a + b:  # @6
            return False  # @7
        while b != 0:  # @9
            remain = a % b  # @10
            a = b  # @11
            b = remain  # @12
        return target % a == 0  # @14
# %%
def solve(data, s):
    a = data.num()
    b = data.num()
    target = data.num()
    data.check(1 <= a and a <= 24, "a 取值为 1 至 24。")
    data.check(1 <= b and b <= 24, "b 取值为 1 至 24。")
    data.check(0 <= target and target <= 100, "target 取值为 0 至 100。")
    return s.canMeasureWater(a, b, target)
