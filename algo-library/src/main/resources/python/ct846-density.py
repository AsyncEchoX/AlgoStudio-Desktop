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
        scale = 1000000000  # @19
        upper = 0  # @20
        for i in range(0, 7):  # @21
            if i >= 3 and i < 6:  # @22
                upper -= scale // period[i]  # @23
            else:  # @24
                upper += (scale - 1) // period[i] + 1  # @25
        value = max(0, n - 4) * scale // upper  # @28
        count = 0  # @29
        for i in range(0, 7):  # @30
            term = value // period[i]  # @31
            if i >= 3 and i < 6:  # @32
                count -= term  # @33
            else:  # @34
                count += term  # @35
        while count < n:  # @38
            x = (value // a + 1) * a  # @39
            y = (value // b + 1) * b  # @40
            z = (value // c + 1) * c  # @41
            value = min(x, min(y, z))  # @42
            count += 1  # @43
        return value  # @45
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    b = data.range(data.num(),1,1000000000)
    c = data.range(data.num(),1,1000000000)
    d = data.range(data.num(),1,1000000000)
    data.check(b*c*d<=10**18 and a*min(b,c,d)<=2000000000,"请检查乘积与演示上界。")
    return s.nthUglyNumber(a, b, c, d)
