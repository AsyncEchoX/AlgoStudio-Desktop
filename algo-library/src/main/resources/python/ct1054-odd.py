class Solution:  # @4 封装本题解法。
    def longestAwesome(self, s: str) -> int:  # @5
        n = len(s)  # @6
        best = 0  # @7
        for l in range(0, n):  # @8
            count = [0] * (10)  # @9
            odd = 0  # @10
            for r in range(l, n):  # @11
                x = int(s[r])  # @12
                count[x] += 1  # @13
                if count[x] % 2 == 1:  # @14
                    odd += 1  # @15
                else:  # @16
                    odd -= 1  # @17
                if odd <= 1:  # @19
                    best = max(best, r - l + 1)  # @20
        return best  # @24
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    return s.longestAwesome(a)
