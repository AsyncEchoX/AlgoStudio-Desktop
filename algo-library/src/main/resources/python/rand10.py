class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.draws = None  # @20
        self.at = 0  # @21

    def rand10(self) -> int:  # @5
        size, x = 1, 0  # @6
        while True:  # @7
            d = self.rand7() - 1  # @8
            x = x * 7 + d  # @9
            size *= 7  # @10
            usable = size - size % 10  # @11
            if x < usable:  # @12
                return x % 10 + 1  # @13
            x -= usable  # @15
            size -= usable  # @16

    def rand7(self) -> int:  # @22
        if self.at == len(self.draws):  # @23
            raise ValueError('请补充 rand7 的返回值')  # @- 输入校验未通过，请补充 rand7 的返回值。
        value = self.draws[self.at]  # @24
        self.at += 1  # @- 更新 self.at，供下一步使用。
        return value  # @- 返回当前调用的结果 value。
# %%
def solve(data, s):
    a = data.ints()
    for d in a:
        data.range(d, 1, 7)
    s.draws = a
    return s.rand10()
