class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProduct(self, nums: list[int]) -> int:  # @5
        hi, lo, best = nums[0], nums[0], nums[0]  # @6
        for i in range(1, len(nums)):  # @7
            x = nums[i]  # @8
            p = checked32(hi * x)  # @9
            q = checked32(lo * x)  # @10
            hi = max(x, max(p, q))  # @11
            lo = min(x, min(p, q))  # @12
            best = max(best, hi)  # @13
        return best  # @15

def checked32(value):  # @- 保持课例约定的 32 位有符号整数范围。
    if not -(2**31) <= value < 2**31:  # @- Python 整数可以更大，这里主动检查跨语言的演示边界。
        raise OverflowError('乘积超出 32 位整数范围')  # @- 超过演示范围时给出明确提示。
    return value  # @- 乘积在允许范围内。
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 40, '请输入 1～40 个整数')
    return s.maxProduct(a)
