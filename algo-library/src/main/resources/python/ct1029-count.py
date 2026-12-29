class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:  # @5
        x = a  # @6
        y = b  # @7
        while y > 0:  # @8
            rem = x % y  # @9
            x = y  # @10
            y = rem  # @11
        unit = a // x * b  # @13
        lo = 1  # @14
        hi = n * min(a, b)  # @15
        while lo < hi:  # @16
            mid = (lo + hi) // 2  # @17
            count = mid // a + mid // b - mid // unit  # @18
            if count < n:  # @19
                lo = mid + 1  # @20
            else:  # @22
                hi = mid  # @23
        return lo % 1000000007  # @26
# %%
def solve(data, s):
    n=data.range(data.num(),1,1000000000)
    a=data.range(data.num(),2,40000)
    b=data.range(data.num(),2,40000)
    return s.nthMagicalNumber(n,a,b)
