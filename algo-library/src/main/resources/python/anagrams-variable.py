class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findAnagrams(self, text: str, pattern: str) -> list[int]:  # @5
        need = {}  # @6
        for ch in pattern:  # @7
            need[ch] = need.get(ch, 0) + 1  # @8
        ans = []  # @10
        left = 0  # @11
        for right in range(len(text)):  # @12
            key = text[right]  # @13
            need[key] = need.get(key, 0) - 1  # @14
            while need[key] < 0:  # @15
                old = text[left]  # @16
                need[old] += 1  # @17
                left += 1  # @18
            if right - left + 1 == len(pattern):  # @20
                ans.append(left)  # @21
        return ans  # @24
# %%
def solve(data, s):
    text = data.units()
    pattern = data.units()
    data.check(0 <= len(text) and len(text) <= 128, "text 长度应在 0 到 128 之间。")
    data.check(1 <= len(pattern) and len(pattern) <= 128, "pattern 长度应在 1 到 128 之间。")
    return s.findAnagrams(text, pattern)
