class Solution:  # @4 封装本题解法。
    def strWithout3a3b(self, a: int, b: int) -> str:  # @5
        preferA = a >= b  # @6
        out = []  # @7
        while a + b > 0:  # @8
            useA = a > b or (a == b and preferA)  # @9
            n = len(out)  # @10
            if n >= 2 and out[-1] == out[-2]:  # @11
                useA = out[-1] == 'b'  # @12
            if useA:  # @14
                out.append('a')  # @15
                a -= 1  # @16
            else:  # @17
                out.append('b')  # @18
                b -= 1  # @19
        return "".join(out)  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),0,40)
    b = data.range(data.num(),0,40)
    data.check(a+b>0 and max(a,b)<=2*(min(a,b)+1),"无法得到非空合法字符串。")
    return s.strWithout3a3b(a,b)
