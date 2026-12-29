class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def verifyPostorder(self, order: list[int]) -> bool:  # @5
        upper = 2147483648  # @6
        stack = []  # @7
        for i in range(len(order) - 1, -1, -1):  # @8
            x = order[i]  # @9
            if x >= upper:  # @10
                return False  # @11
            while len(stack) > 0 and x < stack[-1]:  # @13
                upper = stack[-1]  # @14
                stack.pop()  # @15
            stack.append(x)  # @17
        return True  # @19
# %%
def solve(data, s):
    order = data.ints()
    data.check(len(order) <= 48, "最多输入 48 项。")
    distinctIn = set()
    for xIn in order:
        distinctIn.add(xIn)
    data.check(len(distinctIn) == len(order), "序列中的值不能重复。")
    return s.verifyPostorder(order)
