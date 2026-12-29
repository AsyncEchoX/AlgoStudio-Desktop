class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lengthOfLongestSubstringTwoDistinct(self, text: str) -> int:  # @5
        freq = {}  # @6
        left = 0  # @7
        best = 0  # @8
        for right in range(len(text)):  # @9
            ch = text[right]  # @10
            freq[ch] = freq.get(ch, 0) + 1  # @11
            while len(freq) > 2:  # @12
                drop = text[left]  # @13
                freq[drop] -= 1  # @14
                if freq[drop] == 0:  # @15
                    freq.pop(drop, None)  # @16
                left += 1  # @18
            best = max(best, right - left + 1)  # @20
        return best  # @22
# %%
def solve(data, s):
    text = data.units()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    return s.lengthOfLongestSubstringTwoDistinct(text)
