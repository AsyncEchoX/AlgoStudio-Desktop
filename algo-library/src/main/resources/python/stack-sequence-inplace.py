class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:  # @5
        size = 0  # @6
        j = 0  # @7
        for i in range(len(pushed)):  # @8
            value = pushed[i]  # @9
            pushed[size] = value  # @10
            size += 1  # @11
            while size > 0 and pushed[size - 1] == popped[j]:  # @12
                size -= 1  # @13
                j += 1  # @14
        return size == 0  # @17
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
