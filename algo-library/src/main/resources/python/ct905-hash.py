class Solution:  # @4 封装本题解法。
    def numberOfBoomerangs(self,points):  # @5
        n = len(points)  # @6
        ans = 0  # @7
        for i in range(n):  # @8
            freq = {}  # @9
            for j in range(n):  # @10
                dx = points[i][0]-points[j][0]  # @11
                dy = points[i][1]-points[j][1]  # @12
                d = dx*dx+dy*dy  # @13
                old = freq.get(d,0)  # @14
                ans += 2*old  # @15
                freq[d] = old+1  # @16
        return ans  # @19
# %%
def solve(data,s):
    a=data.grid()
    data.check(1<=len(a)<=12,"输入 1 至 12 个点。")
    data.check(all(len(p)==2 for p in a) and len(set(map(tuple,a)))==len(a),"每点两个坐标且不能重复。")
    for p in a:
        for x in p:
            data.range(x,-10000,10000)
    return s.numberOfBoomerangs(a)
