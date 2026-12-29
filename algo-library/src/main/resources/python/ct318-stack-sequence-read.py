class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:  # @5
        stack = []  # @6
        i = 0  # @7
        for target in popped:  # @8
            while i < len(pushed) and (len(stack) == 0 or stack[-1] != target):  # @9
                stack.append(pushed[i])  # @10
                i += 1  # @11
            if len(stack) == 0 or stack[-1] != target:  # @13
                return False  # @14
            stack.pop()  # @16
        return True  # @18
# %%
def solve(data, s):
    pushed = data.ints()
    popped = data.ints()
    data.check(len(pushed) == len(popped) and len(pushed) <= 64, "两行要等长且最多 64 项。")
    items = set()
    for xIn in pushed:
        items.add(xIn)
    data.check(len(items) == len(pushed), "压入的数字不能重复。")
    for yIn in popped:
        data.check(yIn in items, "弹出序列必须是压入序列的排列。")
        items.discard(yIn)
    return s.validateStackSequences(pushed, popped)
