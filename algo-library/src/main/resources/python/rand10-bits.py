class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.draws = None  # @17
        self.at = 0  # @18

    def rand10(self) -> int:  # @5
        group = 7  # @6
        while group == 7:  # @7
            group = self.rand7()  # @8
        offset = 0 if group % 2 == 1 else 5  # @10
        slot = 7  # @11
        while slot > 5:  # @12
            slot = self.rand7()  # @13
        return offset + slot  # @15

    def rand7(self) -> int:  # @19
        if self.at == len(self.draws):  # @20
            raise ValueError('请补充 rand7 的返回值')  # @- 输入校验未通过，请补充 rand7 的返回值。
        value = self.draws[self.at]  # @21
        self.at += 1  # @- 更新 self.at，供下一步使用。
        return value  # @- 返回当前调用的结果 value。
# %%
def solve(data, s):
    a = data.ints()
    for d in a:
        data.range(d, 1, 7)
    s.draws = a
    return s.rand10()
