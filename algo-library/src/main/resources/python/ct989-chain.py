class Solution:  # @4 封装本题解法。
    def minimumIncompatibility(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        width = n // k  # @7
        size = 1 << n  # @8
        full = size - 1  # @9
        dp = [[0] * (n) for _ in range(size)]  # @10
        for mask in range(0, size):  # @11
            for j in range(0, n):  # @12
                dp[mask][j] = 1000  # @13
        for i in range(0, n):  # @16
            dp[1 << i][i] = 0  # @17
        for mask in range(1, full):  # @19
            fresh = mask.bit_count() % width == 0  # @20
            for j in range(0, n):  # @21
                if dp[mask][j] < 1000:  # @22
                    for i in range(0, n):  # @23
                        if (mask & (1 << i)) == 0 and (fresh or nums[i] > nums[j]):  # @24
                            add = 0  # @25
                            if fresh == False:  # @26
                                add = nums[i] - nums[j]  # @27
                            next = mask | (1 << i)  # @29
                            if dp[mask][j] + add < dp[next][i]:  # @30
                                dp[next][i] = dp[mask][j] + add  # @31
        ans = 1000  # @38
        for i in range(0, n):  # @39
            ans = min(ans, dp[full][i])  # @40
        if ans == 1000:  # @42
            return -1  # @43
        return ans  # @45
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,1,10)
    b = data.range(data.num(),1,10)
    data.check(len(a)%b==0,"分组必须等大。")
    for x in a: data.range(x,1,len(a))
    return s.minimumIncompatibility(a, b)
