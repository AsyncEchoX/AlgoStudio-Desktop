class Solution:  # @4 封装本题解法。
    def smallestStringWithSwaps(self,s,pairs):  # @5
        n = len(s)  # @6
        out = list(s)  # @7
        adj = []  # @8
        for i in range(n):  # @9
            adj.append([])  # @10
        for e in pairs:  # @12
            u,v = e  # @13
            adj[u].append(v)  # @14
            adj[v].append(u)  # @15
        seen = [False]*n  # @17
        for start in range(n):  # @18
            if not seen[start]:  # @19
                ids = []  # @20
                letters = []  # @21
                stack = []  # @22
                seen[start] = True  # @23
                stack.append(start)  # @24
                while stack:  # @25
                    u = stack.pop()  # @26
                    ids.append(u)  # @27
                    letters.append(s[u])  # @28
                    for v in adj[u]:  # @29
                        if not seen[v]:  # @30
                            seen[v] = True  # @31
                            stack.append(v)  # @32
                ids.sort()  # @36
                letters.sort()  # @37
                for k in range(len(ids)):  # @38
                    out[ids[k]] = letters[k]  # @39
        return "".join(out)  # @43
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=20 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 20 的小写字母串。")
    pairs=data.grid()
    data.check(len(pairs)<=32,"至多 32 对交换。")
    for e in pairs:
        data.check(len(e)==2,"每对两个下标。")
        for v in e:
            data.range(v,0,len(a)-1)
    return s.smallestStringWithSwaps(a,pairs)
