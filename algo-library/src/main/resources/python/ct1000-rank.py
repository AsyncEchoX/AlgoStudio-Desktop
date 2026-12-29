class Solution:  # @4 封装本题解法。
    def relativeSortArray(self,a,b):  # @5
        n = len(a)  # @6
        m = len(b)  # @7
        rank = {}  # @8
        for i in range(m):  # @9
            rank[b[i]] = i  # @10
        for x in a:  # @12
            rank.setdefault(x,m+x)  # @13
        order = list(a)  # @15
        order.sort(key=rank.get)  # @16
        for i in range(n):  # @17
            a[i] = order[i]  # @18
        return a  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,0,1000)
    b=data.ints()
    data.check(len(b)>0,"第二行不能为空。")
    data.check(len(set(b))==len(b) and set(b)<=set(a),"次序表须由原数组中的互异值组成。")
    return s.relativeSortArray(a,b)
