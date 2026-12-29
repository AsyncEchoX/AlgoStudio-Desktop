class Solution:  # @4 封装本题解法。
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:  # @5
        period = [a, b, c, 0, 0, 0, 0]  # @6
        for i in range(3, 7):  # @7
            u = period[i - 3]  # @8
            v = period[2 if i == 6 else (i - 2) % 3]  # @9
            x = u  # @10
            y = v  # @11
            while y != 0:  # @12
                rem = x % y  # @13
                x = y  # @14
                y = rem  # @15
            period[i] = u // x * v  # @17
        lo = 1  # @19
        hi = n * min(a, b, c)  # @20
        while lo < hi:  # @21
            value = (lo + hi) // 2  # @22
            count = 0  # @23
            for i in range(0, 7):  # @24
                term = value // period[i]  # @25
                if i >= 3 and i < 6:  # @26
                    count -= term  # @27
                else:  # @28
                    count += term  # @29
            if count >= n:  # @32
                hi = value  # @33
            else:  # @34
                lo = value + 1  # @35
        return lo  # @38
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    b = data.range(data.num(),1,1000000000)
    c = data.range(data.num(),1,1000000000)
    d = data.range(data.num(),1,1000000000)
    data.check(b*c*d<=10**18 and a*min(b,c,d)<=2000000000,"请检查乘积与演示上界。")
    return s.nthUglyNumber(a, b, c, d)
