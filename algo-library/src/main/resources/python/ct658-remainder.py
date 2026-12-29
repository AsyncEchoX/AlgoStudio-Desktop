class Solution:  # @4 封装本题解法。
    def largestMultipleOfThree(self, digits: list[int]) -> str:  # @5
        n = len(digits)  # @6
        a = digits.copy()  # @7
        a.sort()  # @8
        dp = ["", "-", "-"]  # @9
        for i in range(n - 1, 0 - 1, -1):  # @10
            next = dp.copy()  # @11
            for r in range(0, 3):  # @12
                if dp[r] != "-":  # @13
                    to = (r + a[i]) % 3  # @14
                    candidate = dp[r] + str(a[i])  # @15
                    old = next[to]  # @16
                    larger = len(candidate) == len(old) and candidate > old  # @17
                    if old == "-" or len(candidate) > len(old) or larger:  # @18
                        next[to] = candidate  # @19
            dp = next  # @23
        ans = dp[0]  # @25
        if len(ans) > 0 and ans[0] == '0':  # @26
            return "0"  # @27
        return ans  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,18)
    for z in a:
        data.range(z,0,9)
    return s.largestMultipleOfThree(a)
