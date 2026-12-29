class Solution:  # @4 封装解法，每次处理一组独立输入。
    def firstBadVersion(self, n: int, bad: int) -> int:  # @5
        step = 1  # @6
        while step <= n // 2:  # @7
            step *= 2  # @8
        good = 0  # @10
        while step > 0:  # @11
            if step <= n - good:  # @12
                pos = good + step  # @13
                failed = pos >= bad  # @14
                if failed == False:  # @15
                    good = pos  # @16
            step = step // 2  # @19
        return good + 1  # @21
# %%
def solve(data, s):
    n=data.range(data.num(),1,2147483647)
    bad=data.range(data.num(),1,n)
    return s.firstBadVersion(n,bad)
