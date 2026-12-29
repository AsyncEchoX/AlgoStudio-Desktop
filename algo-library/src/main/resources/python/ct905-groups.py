class Solution:  # @4 封装本题解法。
    def numberOfBoomerangs(self,points):  # @5
        n = len(points)  # @6
        ans = 0  # @7
        for i in range(n):  # @8
            a = [0]*n  # @9
            for j in range(n):  # @10
                dx = points[i][0]-points[j][0]  # @11
                dy = points[i][1]-points[j][1]  # @12
                d = dx*dx+dy*dy  # @13
                a[j] = d  # @14
            a.sort()  # @16
            l = 0  # @17
            while l<n:  # @18
                r = l+1  # @19
                while r<n and a[r]==a[l]:  # @20
                    r += 1  # @21
                k = r-l  # @23
                ans += k*(k-1)  # @24
                l = r  # @25
        return ans  # @28
# %%
def solve(data,s):
    a=data.grid()
    data.check(1<=len(a)<=12,"输入 1 至 12 个点。")
    data.check(all(len(p)==2 for p in a) and len(set(map(tuple,a)))==len(a),"每点两个坐标且不能重复。")
    for p in a:
        for x in p:
            data.range(x,-10000,10000)
    return s.numberOfBoomerangs(a)
