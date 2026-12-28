class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lengthOfLongestSubstring(self, s: str) -> int:  # @5
        seen = set()  # @6
        left, best = 0, 0  # @7
        for right in range(len(s)):  # @8
            ch = s[right]  # @9
            while ch in seen:  # @10
                seen.discard(s[left])  # @11
                left += 1  # @12
            seen.add(ch)  # @14
            best = max(best, right - left + 1)  # @15
        return best  # @17
# %%
def solve(data, s):
    text = data.units()
    data.check(len(text) <= 128, '最多 128 个字符')
    return s.lengthOfLongestSubstring(text)
