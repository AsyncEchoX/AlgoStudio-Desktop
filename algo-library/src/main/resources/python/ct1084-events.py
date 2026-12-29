class Solution:  # @4 封装本题解法。
    def maxAliveYear(self,birth,death):  # @5
        best=0  # @6
        answer=1900  # @7
        birth.sort()  # @8
        death.sort()  # @9
        j=0  # @10
        for i in range(len(birth)):  # @11
            year=birth[i]  # @12
            while j<len(death) and death[j]<year:  # @13
                j+=1  # @14
            alive=i+1-j  # @16
            if alive>best:  # @17
                best=alive  # @18
                answer=year  # @19
        return answer  # @22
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
