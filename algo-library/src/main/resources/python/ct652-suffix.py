class Solution:  # @4 封装本题解法。
    def shiftingLetters(self,s,shifts):  # @5
        a = list(s)  # @6
        n = len(shifts)  # @7
        step = 0  # @8
        for i in range(n-1,-1,-1):  # @9
            step = (step + shifts[i]) % 26  # @10
            pos = (ord(a[i])-97+step)%26  # @11
            a[i] = chr(97+pos)  # @12
        return "".join(a)  # @14
# %%
def solve(data,s):
    s0=data.line()
    a=data.ints()
    data.check(1<=len(s0)==len(a)<=60 and all('a'<=x<='z' for x in s0),"需要等长的小写串和位移数组，长度 1 至 60。")
    for x in a:
        data.range(x,0,1000000000)
    return s.shiftingLetters(s0,a)
