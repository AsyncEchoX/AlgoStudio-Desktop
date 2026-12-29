class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxCandies(self, status: list[int], candies: list[int], keys: list[list[int]], boxes: list[list[int]], initial: list[int]) -> int:  # @5
        n = len(status)  # @6
        have = [0] * (n)  # @7
        unlocked = status.copy()  # @8
        used = [0] * (n)  # @9
        ans = 0  # @10
        for x in initial:  # @11
            have[x] = 1  # @12
        changed = True  # @14
        while changed:  # @15
            changed = False  # @16
            for u in range(0, n):  # @17
                if have[u] == 1 and unlocked[u] == 1 and used[u] == 0:  # @18
                    used[u] = 1  # @19
                    changed = True  # @20
                    ans += candies[u]  # @21
                    for p in keys:  # @22
                        if p[0] == u:  # @23
                            unlocked[p[1]] = 1  # @24
                    for p in boxes:  # @27
                        if p[0] == u:  # @28
                            have[p[1]] = 1  # @29
        return ans  # @35
# %%
def solve(data, s):
    s0=data.ints()
    data.check(len(s0)>=1 and len(s0)<=10,"数据尺寸无效。")
    for x in s0: data.range(x,0,1)
    c=data.ints()
    data.check(len(c)>=1 and len(c)<=10,"数据尺寸无效。")
    for x in c: data.range(x,1,1000)
    k=data.grid()
    data.check(len(k)>=0 and len(k)<=24 and (len(k)==0 or len(k[0])==2),"数据尺寸无效。")
    for row in k:
        for x in row: data.range(x,0,9)
    b=data.grid()
    data.check(len(b)>=0 and len(b)<=10 and (len(b)==0 or len(b[0])==2),"数据尺寸无效。")
    for row in b:
        for x in row: data.range(x,0,9)
    start=data.ints()
    data.check(len(start)>=0 and len(start)<=10,"数据尺寸无效。")
    for x in start: data.range(x,0,9)
    data.check(len(s0) == len(c),"状态与糖果数不匹配。")
    n=len(c)
    for x in start:data.range(x,0,n-1)
    for x,y in k+b:data.range(x,0,n-1);data.range(y,0,n-1)
    data.check(all(x!=y for x,y in b) and len({y for x,y in b})==len(b),"包含关系无效。")
    return s.maxCandies(s0,c,k,b,start)
