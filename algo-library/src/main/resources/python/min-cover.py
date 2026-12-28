class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minWindow(self, s: str, p: str) -> str:  # @5
        need = {}  # @6
        if not p:  # @7
            return ''  # @8
        for c in p:  # @10
            need[c] = need.get(c, 0) + 1  # @11
        missing, left = len(p), 0  # @13
        start, best = 0, len(s) + 1  # @14
        for right in range(len(s)):  # @15
            c = s[right]  # @16
            if c in need:  # @17
                count = need.get(c)  # @18
                if count > 0:  # @19
                    missing -= 1  # @- 更新 missing，供下一步使用。
                need[c] = count - 1  # @20
            while missing == 0:  # @22
                if right - left + 1 < best:  # @23
                    start = left  # @24
                    best = right - left + 1  # @25
                d = s[left]  # @27
                left += 1  # @- 更新 left，供下一步使用。
                if d in need:  # @28
                    count = need.get(d) + 1  # @29
                    need[d] = count  # @30
                    if count > 0:  # @31
                        missing += 1  # @- 更新 missing，供下一步使用。
        return '' if best > len(s) else s[start:start + best]  # @35
# %%
def solve(data, s):
    text = data.units()
    p = data.units()
    data.check(len(text) <= 128 and len(p) <= 128, '每串最多 128 个字符')
    return data.characters(s.minWindow(text, p))
