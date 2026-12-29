class Solution:  # @4 封装本题解法。
    def verifyPreorder(self,a):  # @5
        n = len(a)  # @6
        ok = self.visit(a,0,n)  # @7
        return ok  # @8
    def visit(self,a,l,r):  # @10
        if r-l <= 1:  # @11
            return True  # @12
        m = l+1  # @14
        while m < r and a[m] < a[l]:  # @15
            m += 1  # @16
        for i in range(m,r):  # @18
            if a[i] < a[l]:  # @19
                return False  # @20
        ok = self.visit(a,l+1,m) and self.visit(a,m,r)  # @23
        return ok  # @24
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=40 and len(set(a))==len(a),"至多 40 项且数值互异。")
    for x in a:
        data.range(x,1,10000)
    return s.verifyPreorder(a)
