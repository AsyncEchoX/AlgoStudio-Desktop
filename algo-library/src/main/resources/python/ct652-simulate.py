class Solution:  # @4 封装本题解法。
    def shiftingLetters(self,s,shifts):  # @5
        a = list(s)  # @6
        n = len(shifts)  # @7
        for i in range(n):  # @8
            step = shifts[i]%26  # @9
            for j in range(i+1):  # @10
                pos = (ord(a[j])-97+step)%26  # @11
                a[j] = chr(97+pos)  # @12
        return "".join(a)  # @15
# %%
def solve(data,s):
    s0=data.line()
    a=data.ints()
    data.check(1<=len(s0)==len(a)<=60 and all('a'<=x<='z' for x in s0),"需要等长的小写串和位移数组，长度 1 至 60。")
    for x in a:
        data.range(x,0,1000000000)
    return s.shiftingLetters(s0,a)
