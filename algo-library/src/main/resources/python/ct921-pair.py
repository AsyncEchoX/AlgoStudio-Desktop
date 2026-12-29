class Solution:  # @4 封装本题解法。
    def canMakePaliQueries(self,s,q):  # @5
        out = []  # @6
        for query in q:  # @7
            l,r = query[0],query[1]  # @8
            free = set()  # @9
            for i in range(l,r+1):  # @10
                c = s[i]  # @11
                if c in free:  # @12
                    free.remove(c)  # @13
                else:  # @14
                    free.add(c)  # @15
            odd = len(free)  # @18
            ok = odd//2<=query[2]  # @19
            out.append(ok)  # @20
        return out  # @22
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    q=data.grid()
    data.check(len(q)<=20,"至多 20 组查询。")
    for row in q:
        data.check(len(row)==3 and 0<=row[0]<=row[1]<len(a) and 0<=row[2]<=len(a),"查询区间或修改次数无效。")
    return s.canMakePaliQueries(a,q)
