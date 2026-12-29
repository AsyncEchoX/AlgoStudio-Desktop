class Solution:  # @4 封装本题解法。
    def smallestStringWithSwaps(self,s,pairs):  # @5
        n = len(s)  # @6
        out = list(s)  # @7
        parent = [0]*n  # @8
        parent = [-1]*n  # @9
        for e in pairs:  # @10
            a = self.visit(parent,e[0])  # @11
            b = self.visit(parent,e[1])  # @12
            if a!=b:  # @13
                if parent[a]>parent[b]:  # @14
                    tmp = a  # @15
                    a = b  # @16
                    b = tmp  # @17
                parent[a] += parent[b]  # @19
                parent[b] = a  # @20
        freq = [[0]*26 for _ in range(n)]  # @23
        for i in range(n):  # @24
            r = self.visit(parent,i)  # @25
            freq[r][ord(s[i])-ord("a")] += 1  # @26
        for i in range(n):  # @28
            r = self.visit(parent,i)  # @29
            k = 0  # @30
            while freq[r][k]==0:  # @31
                k += 1  # @32
            out[i] = chr(ord("a")+k)  # @34
            freq[r][k] -= 1  # @35
        return "".join(out)  # @37
    def visit(self,parent,x):  # @39
        start = x  # @40
        while parent[x]>=0:  # @41
            p = parent[x]  # @42
            if parent[p]>=0:  # @43
                parent[x] = parent[p]  # @44
            x = parent[x]  # @46
        return x  # @48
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
