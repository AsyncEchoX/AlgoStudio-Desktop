class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minWindow(self, s: str, p: str) -> str:  # @5
        need = {}  # @6
        if not p:  # @7
            return ''  # @8
        for i in range(len(p)):  # @10
            c = p[i]  # @11
            need[c] = need.get(c, 0) + 1  # @12
        start, best = 0, len(s) + 1  # @14
        left = 0  # @- 把右侧计算结果保存到 left。
        while left + len(p) <= len(s):  # @15
            rest = dict(need)  # @16
            missing = len(p)  # @17
            right = left  # @- 把右侧计算结果保存到 right。
            while right < len(s) and right - left + 1 < best:  # @18
                c = s[right]  # @19
                if rest.get(c, 0) > 0:  # @20
                    rest[c] = rest.get(c) - 1  # @21
                    missing -= 1  # @22
                if missing == 0:  # @24
                    start = left  # @25
                    best = right - left + 1  # @26
                    break  # @27
                right += 1  # @- 更新 right，供下一步使用。
            left += 1  # @- 更新 left，供下一步使用。
        return '' if best > len(s) else s[start:start + best]  # @31
# %%
def solve(data, s):
    text = data.units()
    p = data.units()
    data.check(len(text) <= 128 and len(p) <= 128, '每串最多 128 个字符')
    return data.characters(s.minWindow(text, p))
