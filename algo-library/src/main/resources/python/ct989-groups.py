class Solution:  # @4 封装本题解法。
    def minimumIncompatibility(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        width = n // k  # @7
        size = 1 << n  # @8
        full = size - 1  # @9
        cost = [0] * (size)  # @10
        dp = [0] * (size)  # @11
        for mask in range(1, size):  # @12
            dp[mask] = 1000  # @13
            cost[mask] = -1  # @14
            count = mask.bit_count()  # @15
            if count == width:  # @16
                seen = 0  # @17
                lo = n  # @18
                hi = 1  # @19
                for i in range(0, n):  # @20
                    if (mask & (1 << i)) != 0:  # @21
                        seen |= 1 << nums[i]  # @22
                        lo = min(lo, nums[i])  # @23
                        hi = max(hi, nums[i])  # @24
                unique = seen.bit_count()  # @27
                if unique == width:  # @28
                    cost[mask] = hi - lo  # @29
        for mask in range(0, full):  # @33
            if dp[mask] < 1000:  # @34
                rest = full ^ mask  # @35
                first = rest & -rest  # @36
                sub = rest  # @37
                while sub > 0:  # @38
                    if (sub & first) != 0 and cost[sub] >= 0:  # @39
                        next = mask | sub  # @40
                        dp[next] = min(dp[next], dp[mask] + cost[sub])  # @41
                    sub = (sub - 1) & rest  # @43
        ans = dp[full]  # @47
        if ans == 1000:  # @48
            return -1  # @49
        return ans  # @51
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
