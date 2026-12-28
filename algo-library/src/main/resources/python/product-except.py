class Solution:  # @4 把解法和辅助方法放在同一类中。
    def productExceptSelf(self, a: list[int]) -> list[int]:  # @5
        n = len(a)  # @6
        ans = [0] * n  # @7
        if n == 0:  # @8
            return ans  # @9
        ans[0] = 1  # @11
        for i in range(1, n):  # @12
            ans[i] = checked64(ans[i - 1] * a[i - 1])  # @13
        right = 1  # @15
        for i in range(n - 1, -1, -1):  # @16
            ans[i] = checked64(ans[i] * right)  # @17
            if i > 0:  # @18
                right = checked64(right * a[i])  # @19
        return ans  # @22

def checked64(value):  # @- 保持课例约定的 64 位有符号整数范围。
    if not -(2**63) <= value < 2**63:  # @- Python 整数可以更大，这里主动检查跨语言的演示边界。
        raise OverflowError('乘积超出 64 位整数范围')  # @- 超过演示范围时给出明确提示。
    return value  # @- 乘积在允许范围内。
# %%
def solve(data, s):
    return s.productExceptSelf(data.ints())
