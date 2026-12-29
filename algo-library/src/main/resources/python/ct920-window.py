class Solution:  # @4 封装本题解法。
    def balancedString(self, s: str) -> int:  # @5
        n = len(s)  # @6
        letters = "QWER"  # @7
        quota = n // 4  # @8
        outside = [0] * (4)  # @9
        for i in range(0, n):  # @10
            id = letters.index(s[i])  # @11
            outside[id] += 1  # @12
        if outside[0] == quota and outside[1] == quota and outside[2] == quota and outside[3] == quota:  # @14
            return 0  # @15
        left = 0  # @17
        best = n  # @18
        for right in range(0, n):  # @19
            add = letters.index(s[right])  # @20
            outside[add] -= 1  # @21
            while outside[0] <= quota and outside[1] <= quota and outside[2] <= quota and outside[3] <= quota:  # @22
                best = min(best, right - left + 1)  # @23
                drop = letters.index(s[left])  # @24
                outside[drop] += 1  # @25
                left += 1  # @26
        return best  # @29
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),4,64)
    data.check(all(ch in "QWER" for ch in a),"请检查字符串字符。")
    data.check(len(a)%4==0,"长度必须是四的倍数。")
    return s.balancedString(a)
