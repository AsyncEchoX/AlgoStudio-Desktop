class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def strStr(self, text: str, pattern: str) -> int:  # @5
        for start in range(len(text) - len(pattern) + 1):  # @6
            matched = 0  # @7
            while matched < len(pattern) and text[start + matched] == pattern[matched]:  # @8
                matched += 1  # @9
            if matched == len(pattern):  # @11
                return start  # @12
        return -1  # @15
# %%
def solve(data, s):
    text = data.units()
    pattern = data.units()
    data.check(0 <= len(text) and len(text) <= 128, "text 长度应在 0 到 128 之间。")
    data.check(0 <= len(pattern) and len(pattern) <= 64, "pattern 长度应在 0 到 64 之间。")
    return s.strStr(text, pattern)
