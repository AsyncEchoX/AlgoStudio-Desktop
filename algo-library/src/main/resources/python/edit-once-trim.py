class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def oneEditAway(self, first: str, second: str) -> bool:  # @5
        endA = len(first)  # @6
        endB = len(second)  # @7
        if abs(endA - endB) > 1:  # @8
            return False  # @9
        left = 0  # @11
        while left < endA and left < endB and first[left] == second[left]:  # @12
            left += 1  # @13
        while endA > left and endB > left and first[endA - 1] == second[endB - 1]:  # @15
            endA -= 1  # @16
            endB -= 1  # @17
        return endA - left <= 1 and endB - left <= 1  # @19
# %%
def solve(data, s):
    first = data.units()
    second = data.units()
    data.check(0 <= len(first) and len(first) <= 64, "first 长度应在 0 到 64 之间。")
    data.check(0 <= len(second) and len(second) <= 64, "second 长度应在 0 到 64 之间。")
    return s.oneEditAway(first, second)
