class Solution:  # @4 封装本题解法。
    def strWithout3a3b(self, a: int, b: int) -> str:  # @5
        preferA = a >= b  # @6
        out = []  # @7
        x = 'a' if preferA else 'b'  # @8
        y = 'b' if preferA else 'a'  # @9
        high, low = max(a,b), min(a,b)  # @10
        while low > 0:  # @11
            if high > low:  # @12
                out.append(x)  # @13
                high -= 1  # @14
            out.extend((x,y))  # @16
            high -= 1  # @17
            low -= 1  # @18
        while high > 0:  # @20
            out.append(x)  # @21
            high -= 1  # @22
        return "".join(out)  # @24
# %%
def solve(data, s):
    a = data.range(data.num(),0,40)
    b = data.range(data.num(),0,40)
    data.check(a+b>0 and max(a,b)<=2*(min(a,b)+1),"无法得到非空合法字符串。")
    return s.strWithout3a3b(a,b)
