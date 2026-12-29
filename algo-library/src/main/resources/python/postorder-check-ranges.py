class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def verifyPostorder(self, order: list[int]) -> bool:  # @5
        ok = self.validRange(order, 0, len(order))  # @6
        return ok  # @7

    def validRange(self, order: list[int], left: int, right: int) -> bool:  # @10
        if right - left <= 1:  # @11
            return True  # @12
        root = order[right - 1]  # @14
        mid = left  # @15
        while mid < right - 1 and order[mid] < root:  # @16
            mid += 1  # @17
        for i in range(mid, right - 1):  # @19
            if order[i] < root:  # @20
                return False  # @21
        ok = self.validRange(order, left, mid)  # @24
        if not ok:  # @25
            return False  # @26
        ok = self.validRange(order, mid, right - 1)  # @28
        return ok  # @29
# %%
def solve(data, s):
    order = data.ints()
    data.check(len(order) <= 48, "最多输入 48 项。")
    distinctIn = set()
    for xIn in order:
        distinctIn.add(xIn)
    data.check(len(distinctIn) == len(order), "序列中的值不能重复。")
    return s.verifyPostorder(order)
