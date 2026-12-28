class Solution:  # @4 把解法和辅助方法放在同一类中。
    def add(self, diff, c: str, delta: int) -> None:  # @5
        value = diff.get(c, 0) + delta  # @6
        if value == 0:  # @7
            diff.pop(c, None)  # @- 差值归零后移除这个字符，字典为空就表示频数完全相同。
        else:  # @- 前面的条件都不成立时，进入这个分支。
            diff[c] = value  # @8

    def findAnagrams(self, s: str, p: str) -> list[int]:  # @11
        ans = []  # @12
        diff = {}  # @13
        m = len(p)  # @14
        for i in range(m):  # @15
            self.add(diff, p[i], -1)  # @16
        for right in range(len(s)):  # @18
            self.add(diff, s[right], 1)  # @19
            if right >= m:  # @20
                self.add(diff, s[right - m], -1)  # @21
            if right + 1 >= m and not diff:  # @23
                ans.append(right - m + 1)  # @24
        return ans  # @27
# %%
def solve(data, s):
    text = data.units()
    p = data.units()
    data.check(len(text) <= 128 and len(p) <= 128 and p, '主串最多 128 个字符，模式长度须为 1 至 128')
    return s.findAnagrams(text, p)
