class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubstring(self, text: str, k: int) -> int:  # @5
        best = 0  # @6
        for kinds in range(1, min(26, len(text) // k) + 1):  # @7
            count = [0] * 26  # @8
            left = 0  # @9
            distinct = 0  # @10
            ready = 0  # @11
            for right in range(len(text)):  # @12
                idx = ord(text[right]) - ord('a')  # @13
                count[idx] += 1  # @14
                if count[idx] == 1:  # @15
                    distinct += 1  # @16
                if count[idx] == k:  # @18
                    ready += 1  # @19
                while distinct > kinds:  # @21
                    remove = ord(text[left]) - ord('a')  # @22
                    if count[remove] == k:  # @23
                        ready -= 1  # @24
                    count[remove] -= 1  # @26
                    if count[remove] == 0:  # @27
                        distinct -= 1  # @28
                    left += 1  # @30
                if ready == kinds:  # @32
                    best = max(best, right - left + 1)  # @33
        return best  # @37
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 36, "text 长度应在 0 到 36 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= k and k <= 1000, "k 取值为 1 至 1000。")
    return s.longestSubstring(text, k)
