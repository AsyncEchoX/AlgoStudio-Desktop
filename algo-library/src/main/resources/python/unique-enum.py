class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lengthOfLongestSubstring(self, s: str) -> int:  # @5
        best = 0  # @6
        for i in range(len(s)):  # @7
            seen = set()  # @8
            for j in range(i, len(s)):  # @9
                ch = s[j]  # @10
                if ch in seen:  # @11
                    break  # @- 结束当前循环，转到循环之后。
                seen.add(ch)  # @- 当前字符还未出现，把它登记到本次枚举的集合。
                best = max(best, j - i + 1)  # @12
        return best  # @15
# %%
def solve(data, s):
    text = data.units()
    data.check(len(text) <= 128, '最多 128 个字符')
    return s.lengthOfLongestSubstring(text)
