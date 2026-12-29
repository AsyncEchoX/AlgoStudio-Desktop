class Solution:  # @4 封装本题解法。
    def plusOne(self,digits):  # @5
        n = len(digits)  # @6
        for i in range(n-1,-1,-1):  # @7
            if digits[i] < 9:  # @8
                digits[i] += 1  # @9
                return digits  # @10
            digits[i] = 0  # @12
        out = [0]*(n+1)  # @14
        out[0] = 1  # @15
        return out  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=80 and (len(a)==1 or a[0]!=0),"需要 1 至 80 位且无前导零。")
    for x in a:
        data.range(x,0,9)
    return s.plusOne(a)
