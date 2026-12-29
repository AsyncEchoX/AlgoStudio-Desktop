class Solution:  # @4 封装本题解法。
    def maxAliveYear(self,birth,death):  # @5
        best=0  # @6
        answer=1900  # @7
        diff=[0]*102  # @8
        for i in range(len(birth)):  # @9
            begin=birth[i]-1900  # @10
            end=death[i]-1900+1  # @11
            diff[begin]+=1  # @12
            diff[end]-=1  # @13
        alive=0  # @15
        for year in range(1900,2001):  # @16
            i=year-1900  # @17
            alive+=diff[i]  # @18
            if alive>best:  # @19
                best=alive  # @20
                answer=year  # @21
        return answer  # @24
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1900,2000)
    b=data.ints()
    data.check(1<=len(b)<=40,"数量应为 1 至 40 项。")
    for x in b:
        data.range(x,1900,2000)
    data.check(len(a)==len(b),"两行需要等长。")
    data.check(all(x<=y for x,y in zip(a,b)),"出生不能晚于死亡。")
    return s.maxAliveYear(a,b)
