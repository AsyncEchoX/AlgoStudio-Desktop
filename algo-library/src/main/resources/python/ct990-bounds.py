class Solution:  # @4 封装本题解法。
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:  # @5
        n = len(intervals)  # @6
        cap = 0  # @7
        for i in range(0, n):  # @8
            cap = max(cap, intervals[i][1] + 1)  # @9
        dp = [0] * (cap + 1)  # @11
        changed = True  # @12
        while changed:  # @13
            changed = False  # @14
            for i in range(1, cap + 1):  # @15
                if dp[i] < dp[i - 1]:  # @16
                    dp[i] = dp[i - 1]  # @17
                    changed = True  # @18
            for i in range(cap, 0, -1):  # @21
                if dp[i - 1] < dp[i] - 1:  # @22
                    dp[i - 1] = dp[i] - 1  # @23
                    changed = True  # @24
            for i in range(0, n):  # @27
                a = intervals[i][0]  # @28
                b = intervals[i][1] + 1  # @29
                if dp[b] < dp[a] + 2:  # @30
                    dp[b] = dp[a] + 2  # @31
                    changed = True  # @32
        return dp[cap]  # @36
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,24)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,0,80)
    for row in a: data.check(row[0]<row[1],"左端点应小于右端点。")
    return s.intersectionSizeTwo(a)
