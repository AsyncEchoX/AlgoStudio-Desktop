class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:  # @5
        x = a  # @6
        y = b  # @7
        while y > 0:  # @8
            rem = x % y  # @9
            x = y  # @10
            y = rem  # @11
        unit = a // x * b  # @13
        size = unit // a + unit // b - 1  # @14
        blocks = (n - 1) // size  # @15
        skip = (n - 1) % size  # @16
        p = a  # @17
        q = b  # @18
        i = 0  # @19
        stride = 1 + skip // 128  # @20
        while i < skip:  # @21
            stop = min(skip, i + stride)  # @22
            while i < stop:  # @23
                z = min(p, q)  # @24
                if p == z:  # @25
                    p += a  # @26
                if q == z:  # @28
                    q += b  # @29
                i += 1  # @31
        answer = blocks * unit + min(p,q)  # @34
        return answer % 1000000007  # @35
# %%
def solve(data, s):
    n=data.range(data.num(),1,1000000000)
    a=data.range(data.num(),2,40000)
    b=data.range(data.num(),2,40000)
    return s.nthMagicalNumber(n,a,b)
