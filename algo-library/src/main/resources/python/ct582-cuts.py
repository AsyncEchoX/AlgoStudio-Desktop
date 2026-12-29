class Solution:  # @4 封装本题解法。
    def mergeStones(self, stones: list[int], k: int) -> int:  # @5
        n = len(stones)  # @6
        if (n - 1) % (k - 1) != 0:  # @7
            return -1  # @8
        prefix = [0] * (n + 1)  # @10
        for i in range(n):  # @11
            prefix[i + 1] = prefix[i] + stones[i]  # @12
        full = (1 << (n - 1)) - 1  # @14
        dp = [0] * (full + 1)  # @15
        dp = [1000000] * (full + 1)  # @16
        dp[full] = 0  # @17
        for mask in range(full, 0, -1):  # @18
            if dp[mask] == 1000000:  # @19
                continue  # @20
            pos = [0] * (n + 1)  # @22
            size = 0  # @23
            for p in range(1, n + 1):  # @24
                if p == n or (mask & (1 << (p - 1))) != 0:  # @25
                    size += 1  # @26
                    pos[size] = p  # @27
            for i in range(size - k + 1):  # @30
                l, r = pos[i], pos[i + k]  # @31
                next = mask & ~((1 << (r - 1)) - (1 << l))  # @32
                cost = dp[mask] + prefix[r] - prefix[l]  # @33
                dp[next] = min(dp[next], cost)  # @34
        return dp[0]  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,9)
    for x in a:
        data.range(x,1,100)
    return s.mergeStones(a,data.range(data.num(),2,9))
