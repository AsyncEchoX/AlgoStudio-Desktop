class Solution:  # @4 封装本题解法。
    def canMakePaliQueries(self,s,q):  # @5
        out = []  # @6
        n = len(s)  # @7
        pref = [0]*(n+1)  # @8
        for i in range(n):  # @9
            bit = ord(s[i])-ord("a")  # @10
            pref[i+1] = pref[i]^(1<<bit)  # @11
        for query in q:  # @13
            l,r = query[0],query[1]  # @14
            mask = pref[r+1]^pref[l]  # @15
            odd = mask.bit_count()  # @16
            ok = odd//2<=query[2]  # @17
            out.append(ok)  # @18
        return out  # @20
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    q=data.grid()
    data.check(len(q)<=20,"至多 20 组查询。")
    for row in q:
        data.check(len(row)==3 and 0<=row[0]<=row[1]<len(a) and 0<=row[2]<=len(a),"查询区间或修改次数无效。")
    return s.canMakePaliQueries(a,q)
