class Solution:  # @4 封装本题解法。
    def numberOfSubstrings(self, s: str) -> int:  # @5
        n = len(s)  # @6
        total = 0  # @7
        count = [0] * (3)  # @8
        left = 0  # @9
        for r in range(0, n):  # @10
            c = ord(s[r]) - ord('a')  # @11
            count[c] += 1  # @12
            while count[0] > 0 and count[1] > 0 and count[2] > 0:  # @13
                out = ord(s[left]) - ord('a')  # @14
                count[out] -= 1  # @15
                left += 1  # @16
            total += left  # @18
        return total  # @20
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),3,60)
    data.check(all(ch in "abc" for ch in a),"请检查字符串字符。")
    return s.numberOfSubstrings(a)
