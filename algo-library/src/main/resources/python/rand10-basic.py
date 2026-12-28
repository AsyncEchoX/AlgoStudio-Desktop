class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.draws = None  # @15
        self.at = 0  # @16

    def rand10(self) -> int:  # @5
        while True:  # @6
            row = self.rand7() - 1  # @7
            col = self.rand7() - 1  # @8
            x = row * 7 + col  # @9
            if x < 40:  # @10
                return x % 10 + 1  # @11

    def rand7(self) -> int:  # @17
        if self.at == len(self.draws):  # @18
            raise ValueError('请补充 rand7 的返回值')  # @- 输入校验未通过，请补充 rand7 的返回值。
        value = self.draws[self.at]  # @19
        self.at += 1  # @- 更新 self.at，供下一步使用。
        return value  # @- 返回当前调用的结果 value。
# %%
def solve(data, s):
    a = data.ints()
    for d in a:
        data.range(d, 1, 7)
    s.draws = a
    return s.rand10()
