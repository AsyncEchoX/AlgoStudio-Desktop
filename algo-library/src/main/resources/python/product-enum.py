class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProduct(self, a: list[int]) -> int:  # @5
        best = a[0]  # @6
        for l in range(len(a)):  # @7
            p = 1  # @8
            for r in range(l, len(a)):  # @9
                p = checked32(p * a[r])  # @10
                best = max(best, p)  # @11
        return best  # @14

def checked32(value):  # @- 保持课例约定的 32 位有符号整数范围。
    if not -(2**31) <= value < 2**31:  # @- Python 整数可以更大，这里主动检查跨语言的演示边界。
        raise OverflowError('乘积超出 32 位整数范围')  # @- 超过演示范围时给出明确提示。
    return value  # @- 乘积在允许范围内。
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 40, '请输入 1～40 个整数')
    return s.maxProduct(a)
