class Solution:  # @4 封装本题解法。
    def findString(self,a,target):  # @5
        l = 0  # @6
        r = len(a)-1  # @7
        ans = -1  # @8
        while l<=r:  # @9
            m = (l+r)//2  # @10
            i = m  # @11
            while i>=l and not a[i]:  # @12
                i -= 1  # @13
            if i<l or a[i]<target:  # @15
                l = m+1  # @16
            else:  # @17
                if a[i]==target:  # @18
                    ans = i  # @19
                r = i-1  # @21
        return ans  # @24
# %%
def solve(data,s):
    a=data.words()
    t=data.line()
    prev=""
    def valid(x):
        return 1<=len(x)<=16 and all("a"<=v<="z" for v in x)
    data.check(len(a)<=40 and valid(t),"至多 40 项，目标为 1 至 16 个小写字母。")
    for i,x in enumerate(a):
        if x=="-":
            a[i]=""
        else:
            data.check(valid(x) and x>=prev,"非空项须为有序小写单词。")
            prev=x
    return s.findString(a,t)
