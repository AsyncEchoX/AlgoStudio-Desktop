class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lengthOfLongestSubstringTwoDistinct(self, text: str) -> int:  # @5
        if len(text) == 0:  # @6
            return 0  # @7
        last = text[0]  # @9
        other = last  # @10
        run = 0  # @11
        size = 0  # @12
        best = 0  # @13
        for ch in text:  # @14
            if ch == last or ch == other:  # @15
                size += 1  # @16
            else:  # @17
                size = run + 1  # @18
            if ch == last:  # @20
                run += 1  # @21
            else:  # @22
                other = last  # @23
                last = ch  # @24
                run = 1  # @25
            best = max(best, size)  # @27
        return best  # @29
# %%
def solve(data, s):
    text = data.units()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    return s.lengthOfLongestSubstringTwoDistinct(text)
