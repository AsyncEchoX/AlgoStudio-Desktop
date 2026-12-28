class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProduct(self, a: list[int]) -> int:  # @5
        best = a[0]  # @6
        front, back = 1, 1  # @7
        for i in range(len(a)):  # @8
            j = len(a) - 1 - i  # @9
            front = checked32(front * a[i])  # @10
            back = checked32(back * a[j])  # @11
            best = max(best, max(front, back))  # @12
            if front == 0:  # @13
                front = 1  # @14
            if back == 0:  # @16
                back = 1  # @17
        return best  # @20

def checked32(value):  # @- 保持课例约定的 32 位有符号整数范围。
    if not -(2**31) <= value < 2**31:  # @- Python 整数可以更大，这里主动检查跨语言的演示边界。
        raise OverflowError('乘积超出 32 位整数范围')  # @- 超过演示范围时给出明确提示。
    return value  # @- 乘积在允许范围内。
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 40, '请输入 1～40 个整数')
    return s.maxProduct(a)
