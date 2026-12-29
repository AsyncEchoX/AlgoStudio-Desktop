class Solution:  # @4 封装本题解法。
    def plusOne(self,digits):  # @5
        n = len(digits)  # @6
        pivot = -1  # @7
        for i in range(n):  # @8
            if digits[i] != 9:  # @9
                pivot = i  # @10
        if pivot >= 0:  # @13
            result = [0]*n  # @14
            for i in range(pivot):  # @15
                result[i] = digits[i]  # @16
            result[pivot] = digits[pivot]+1  # @18
            return result  # @19
        out = [0]*(n+1)  # @21
        out[0] = 1  # @22
        return out  # @23
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=80 and (len(a)==1 or a[0]!=0),"需要 1 至 80 位且无前导零。")
    for x in a:
        data.range(x,0,9)
    return s.plusOne(a)
