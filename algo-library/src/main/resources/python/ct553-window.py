class Solution:  # @4 封装本题解法。
    def maxRepOpt1(self, text: str) -> int:  # @5
        n = len(text)  # @6
        count = [0] * 26  # @7
        for i in range(n):  # @8
            c = ord(text[i]) - ord('a')  # @9
            count[c] += 1  # @10
        best = 0  # @12
        for c in range(26):  # @13
            if count[c] == 0:  # @14
                continue  # @15
            left, bad = 0, 0  # @17
            for right in range(n):  # @18
                if ord(text[right]) - ord('a') != c:  # @19
                    bad += 1  # @20
                while bad > 1:  # @22
                    if ord(text[left]) - ord('a') != c:  # @23
                        bad -= 1  # @24
                    left += 1  # @26
                best = max(best, min(count[c], right - left + 1))  # @28
        return best  # @31
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 60 and all('a' <= c <= 'z' for c in a), '请核对小写字母与长度。')
    return s.maxRepOpt1(a)
