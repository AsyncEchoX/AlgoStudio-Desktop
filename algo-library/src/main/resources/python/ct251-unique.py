class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lengthOfLongestSubstring(self, s: str) -> int:  # @5
        last = {}  # @6
        left, best = 0, 0  # @7
        for right in range(len(s)):  # @8
            c = s[right]  # @9
            old = last.get(c, -1)  # @10
            left = max(left, old + 1)  # @11
            last[c] = right  # @12
            best = max(best, right - left + 1)  # @13
        return best  # @15
# %%
def solve(data, s):
    text = data.units()
    data.check(len(text) <= 128, '最多 128 个字符')
    return s.lengthOfLongestSubstring(text)
