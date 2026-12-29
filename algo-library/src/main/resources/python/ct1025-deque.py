class Solution:  # @4 封装本题解法。
    def cheapestJump(self, coins: list[int], maxJump: int) -> list[int]:  # @5
        n = len(coins)  # @6
        inf = 1000000  # @7
        dp = [0] * (n)  # @8
        next = [0] * (n)  # @9
        q = [0] * (n)  # @10
        head = 0  # @11
        tail = 0  # @12
        for i in range(n - 1, 0 - 1, -1):  # @13
            while head < tail and q[head] > i + maxJump:  # @14
                head += 1  # @15
            dp[i] = inf  # @17
            next[i] = n  # @18
            if coins[i] >= 0:  # @19
                if i == n - 1:  # @20
                    dp[i] = coins[i]  # @21
                else:  # @22
                    if head < tail:  # @23
                        next[i] = q[head]  # @24
                        dp[i] = coins[i] + dp[next[i]]  # @25
            if dp[i] < inf:  # @29
                while head < tail and dp[q[tail - 1]] >= dp[i]:  # @30
                    tail -= 1  # @31
                q[tail] = i  # @33
                tail += 1  # @34
        ans = []  # @37
        if dp[0] < inf:  # @38
            i = 0  # @39
            while i < n:  # @40
                ans.append(i + 1)  # @41
                i = next[i]  # @42
        return ans  # @45
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1,100)
    b = data.range(data.num(),1,64)
    data.check(a[0]>=0,"起点可通行。")
    return s.cheapestJump(a, b)
