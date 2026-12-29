class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lengthOfLongestSubstringKDistinct(self, text: str, k: int) -> int:  # @5
        best = 0  # @6
        for left in range(len(text)):  # @7
            seen = set()  # @8
            for right in range(left, len(text)):  # @9
                seen.add(text[right])  # @10
                if len(seen) > k:  # @11
                    break  # @12
                best = max(best, right - left + 1)  # @14
        return best  # @17
# %%
def solve(data, s):
    text = data.units()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 48, "text 长度应在 0 到 48 之间。")
    data.check(0 <= k and k <= 100, "k 取值为 0 至 100。")
    return s.lengthOfLongestSubstringKDistinct(text, k)
