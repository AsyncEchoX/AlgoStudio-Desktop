class Solution:  # @4 封装本题解法。
    def numberOfSubstrings(self, s: str) -> int:  # @5
        n = len(s)  # @6
        total = 0  # @7
        last = [-1] * 3  # @8
        for r in range(0, n):  # @9
            c = ord(s[r]) - ord('a')  # @10
            last[c] = r  # @11
            limit = min(last[0], min(last[1], last[2]))  # @12
            total += limit + 1  # @13
        return total  # @15
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),3,60)
    data.check(all(ch in "abc" for ch in a),"请检查字符串字符。")
    return s.numberOfSubstrings(a)
