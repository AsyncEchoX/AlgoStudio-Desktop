class Solution:  # @4 封装本题解法。
    def minimumEffort(self, tasks: list[list[int]]) -> int:  # @5
        n = len(tasks)  # @6
        size = 1 << n  # @7
        dp = [0] * (size)  # @8
        for mask in range(1, size):  # @9
            dp[mask] = 1000000  # @10
            for i in range(0, n):  # @11
                if (mask & (1 << i)) != 0:  # @12
                    rest = mask ^ (1 << i)  # @13
                    reserve = tasks[i][0] + dp[rest]  # @14
                    cost = max(tasks[i][1], reserve)  # @15
                    dp[mask] = min(dp[mask], cost)  # @16
        return dp[size - 1]  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,10)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,10000)
    for row in a: data.check(row[0]<=row[1],"消耗不能超过门槛。")
    return s.minimumEffort(a)
