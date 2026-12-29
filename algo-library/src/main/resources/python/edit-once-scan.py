class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def oneEditAway(self, first: str, second: str) -> bool:  # @5
        m = len(first)  # @6
        n = len(second)  # @7
        if abs(m - n) > 1:  # @8
            return False  # @9
        i = 0  # @11
        j = 0  # @12
        changed = False  # @13
        while i < m and j < n:  # @14
            if first[i] == second[j]:  # @15
                i += 1  # @16
                j += 1  # @17
            else:  # @18
                if changed:  # @19
                    return False  # @20
                changed = True  # @22
                if m >= n:  # @23
                    i += 1  # @24
                if n >= m:  # @26
                    j += 1  # @27
        return True  # @31
# %%
def solve(data, s):
    first = data.units()
    second = data.units()
    data.check(0 <= len(first) and len(first) <= 64, "first 长度应在 0 到 64 之间。")
    data.check(0 <= len(second) and len(second) <= 64, "second 长度应在 0 到 64 之间。")
    return s.oneEditAway(first, second)
