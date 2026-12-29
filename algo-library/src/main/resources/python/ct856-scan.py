class Solution:  # @4 封装本题解法。
    def findString(self,a,target):  # @5
        n = len(a)  # @6
        for i in range(n):  # @7
            word = a[i]  # @8
            if word==target:  # @9
                return i  # @10
        return -1  # @13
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
