class Solution:  # @4 封装解法，每次处理一组独立输入。
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:  # @5
        n = len(people)  # @6
        people.sort(key=lambda a: (a[0],-a[1]))  # @7
        out = [[0] * (2) for _ in range(n)]  # @8
        free = [False] * n  # @9
        free = [True] * n  # @10
        for p in people:  # @11
            remain = p[1]  # @12
            for i in range(0, n):  # @13
                if free[i]:  # @14
                    if remain == 0:  # @15
                        out[i] = p  # @16
                        free[i] = False  # @17
                        break  # @18
                    remain -= 1  # @20
        return out  # @24
# %%
def solve(data, s):
    a=data.grid()
    data.check(1<=len(a)<=16 and len(a[0])==2,"需要身高和人数。")
    for p in a:
        data.range(p[0],0,100)
        k = sum(h>p[0] or (h==p[0] and j<p[1]) for h,j in a)
        data.check(a.count(p)==1 and 0<=p[1]<=k,"计数不合法。")
    return s.reconstructQueue(a)
