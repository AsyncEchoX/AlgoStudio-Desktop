class Solution:  # @4 封装本题解法。
    def maxRepOpt1(self, text: str) -> int:  # @5
        n = len(text)  # @6
        count = [0] * 26  # @7
        for i in range(n):  # @8
            c = ord(text[i]) - ord('a')  # @9
            count[c] += 1  # @10
        best = 0  # @12
        i = 0  # @13
        while i < n:  # @14
            j = i + 1  # @15
            while j < n and text[j] == text[i]:  # @16
                j += 1  # @17
            end = j + 1  # @19
            while end < n and text[end] == text[i]:  # @20
                end += 1  # @21
            total = count[ord(text[i]) - ord('a')]  # @23
            best = max(best, min(total, end - i))  # @24
            i = j  # @25
        return best  # @27
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 60 and all('a' <= c <= 'z' for c in a), '请核对小写字母与长度。')
    return s.maxRepOpt1(a)
