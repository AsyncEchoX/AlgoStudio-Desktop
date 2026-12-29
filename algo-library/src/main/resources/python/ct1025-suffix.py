class Solution:  # @4 封装本题解法。
    def cheapestJump(self, coins: list[int], maxJump: int) -> list[int]:  # @5
        n = len(coins)  # @6
        inf = 1000000  # @7
        dp = [0] * (n)  # @8
        next = [0] * (n)  # @9
        for i in range(n - 1, 0 - 1, -1):  # @10
            dp[i] = inf  # @11
            next[i] = n  # @12
            if coins[i] >= 0:  # @13
                if i == n - 1:  # @14
                    dp[i] = coins[i]  # @15
                end = min(n - 1, i + maxJump)  # @17
                for j in range(i + 1, end + 1):  # @18
                    cost = coins[i] + dp[j]  # @19
                    if cost < dp[i]:  # @20
                        dp[i] = cost  # @21
                        next[i] = j  # @22
        ans = []  # @27
        if dp[0] < inf:  # @28
            i = 0  # @29
            while i < n:  # @30
                ans.append(i + 1)  # @31
                i = next[i]  # @32
        return ans  # @35
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1,100)
    b = data.range(data.num(),1,64)
    data.check(a[0]>=0,"起点可通行。")
    return s.cheapestJump(a, b)
