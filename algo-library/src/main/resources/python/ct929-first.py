class Solution:  # @4 封装本题解法。
    def maxLengthBetweenEqualCharacters(self,s):  # @5
        best = -1  # @6
        n = len(s)  # @7
        first = [0]*26  # @8
        first = [-1]*26  # @9
        for i in range(n):  # @10
            k = ord(s[i])-ord("a")  # @11
            if first[k]<0:  # @12
                first[k] = i  # @13
            else:  # @14
                best = max(best,i-first[k]-1)  # @15
        return best  # @18
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    return s.maxLengthBetweenEqualCharacters(a)
