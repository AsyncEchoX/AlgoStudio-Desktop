class Solution:  # @4 封装本题解法。
    def findMaxAverage(self,a,k):  # @5
        n = len(a)  # @6
        s = [0]*(n+1)  # @7
        for i in range(n):  # @8
            s[i+1] = s[i]+a[i]  # @9
        hull = [0]*(n+1)  # @11
        size = 0  # @12
        num,den = s[k],k  # @13
        for r in range(k,n+1):  # @14
            x = r-k  # @15
            while size>=2:  # @16
                u,v = hull[size-2],hull[size-1]  # @17
                if (s[v]-s[u])*(x-v)<(s[x]-s[v])*(v-u):  # @18
                    break  # @19
                size -= 1  # @21
            hull[size] = x  # @23
            size += 1  # @24
            l,h = 0,size-1  # @25
            while l<h:  # @26
                m = (l+h)//2  # @27
                u,v = hull[m],hull[m+1]  # @28
                if (s[r]-s[u])*(r-v)<=(s[r]-s[v])*(r-u):  # @29
                    l = m+1  # @30
                else:  # @31
                    h = m  # @32
            start = hull[l]  # @35
            if (s[r]-s[start])*den>num*(r-start):  # @36
                num = s[r]-s[start]  # @37
                den = r-start  # @38
        return num/den  # @41
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,-10000,10000)
    return s.findMaxAverage(a,data.range(data.num(),1,len(a)))
