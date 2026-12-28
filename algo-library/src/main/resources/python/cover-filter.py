class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minWindow(self, s: str, p: str) -> str:  # @5
        need = {}  # @6
        if not p:  # @7
            return ''  # @8
        for i in range(len(p)):  # @10
            c = p[i]  # @11
            need[c] = need.get(c, 0) + 1  # @12
        start, best = 0, len(s) + 1  # @14
        idx = []  # @15
        for i in range(len(s)):  # @16
            if s[i] in need:  # @17
                idx.append(i)  # @18
        l, missing = 0, len(p)  # @21
        r = 0  # @- 把右侧计算结果保存到 r。
        while r < len(idx):  # @22
            right = idx[r]  # @23
            c = s[right]  # @24
            count = need.get(c)  # @25
            if count > 0:  # @26
                missing -= 1  # @27
            need[c] = count - 1  # @29
            while missing == 0:  # @30
                left = idx[l]  # @31
                l += 1  # @- 更新 l，供下一步使用。
                if right - left + 1 < best:  # @32
                    start = left  # @33
                    best = right - left + 1  # @34
                out = s[left]  # @36
                need[out] = need.get(out) + 1  # @37
                if need.get(out) > 0:  # @38
                    missing += 1  # @39
            r += 1  # @- 更新 r，供下一步使用。
        return '' if best > len(s) else s[start:start + best]  # @44
# %%
def solve(data, s):
    text = data.units()
    p = data.units()
    data.check(len(text) <= 128 and len(p) <= 128, '每串最多 128 个字符')
    return data.characters(s.minWindow(text, p))
