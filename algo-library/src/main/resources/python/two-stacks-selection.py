class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortStack(self, stack: list[int]) -> None:  # @5
        saved = []  # @6
        remain = len(stack)  # @7
        while remain > 1:  # @8
            best = stack[-1]  # @9
            stack.pop()  # @10
            for i in range(1, remain):  # @11
                value = stack[-1]  # @12
                stack.pop()  # @13
                if value > best:  # @14
                    saved.append(best)  # @15
                    best = value  # @16
                else:  # @17
                    saved.append(value)  # @18
            stack.append(best)  # @21
            while len(saved) > 0:  # @22
                stack.append(saved[-1])  # @23
                saved.pop()  # @24
            remain -= 1  # @26
        return  # @28
# %%
def solve(data, s):
    stack=list(reversed(data.ints()))
    data.check(0 <= len(stack) and len(stack) <= 24, "stack 长度应在 0 到 24 之间。")
    for item in stack:
        data.check(-2147483648 <= item and item <= 2147483647, "stack 每个值应在 -2147483648 至 2147483647 之间。")
    s.sortStack(stack)
    return list(reversed(stack))
