class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortStack(self, stack: list[int]) -> None:  # @5
        saved = []  # @6
        while len(stack) > 0:  # @7
            value = stack[-1]  # @8
            stack.pop()  # @9
            while len(saved) > 0 and saved[-1] > value:  # @10
                stack.append(saved[-1])  # @11
                saved.pop()  # @12
            saved.append(value)  # @14
        while len(saved) > 0:  # @16
            stack.append(saved[-1])  # @17
            saved.pop()  # @18
        return  # @20
# %%
def solve(data, s):
    stack=list(reversed(data.ints()))
    data.check(0 <= len(stack) and len(stack) <= 24, "stack 长度应在 0 到 24 之间。")
    for item in stack:
        data.check(-2147483648 <= item and item <= 2147483647, "stack 每个值应在 -2147483648 至 2147483647 之间。")
    s.sortStack(stack)
    return list(reversed(stack))
