class Solution:  # @4 封装本题解法。
    def reachNumber(self, target: int) -> int:  # @5
        goal = abs(target)  # @6
        best = 50004  # @7
        for r in range(0, 4):  # @8
            parity = (r * (r + 1) // 2) % 2  # @9
            if parity == goal % 2:  # @10
                lo = 0  # @11
                hi = min(abs(target), 12500)  # @12
                while lo < hi:  # @13
                    mid = (lo + hi) // 2  # @14
                    steps = 4 * mid + r  # @15
                    sum = steps * (steps + 1) // 2  # @16
                    if sum >= goal:  # @17
                        hi = mid  # @18
                    else:  # @19
                        lo = mid + 1  # @20
                best = min(best, 4 * lo + r)  # @23
        return best  # @26
# %%
def solve(data, s):
    a = data.range(data.num(),-1000000000,1000000000)
    data.check(a!=0,"目标不能为零。")
    return s.reachNumber(a)
