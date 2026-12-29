class Solution:  # @4 封装本题解法。
    def kidsWithCandies(self,a,extra):  # @5
        out = []  # @6
        for x in a:  # @7
            goal = x+extra  # @8
            ok = True  # @9
            for other in a:  # @10
                if other>goal:  # @11
                    ok = False  # @12
                    break  # @13
            out.append(ok)  # @16
        return out  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=24,"数量应为 2 至 24 项。")
    for x in a:
        data.range(x,1,100)
    return s.kidsWithCandies(a,data.range(data.num(),1,50))
