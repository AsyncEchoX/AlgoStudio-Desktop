class Solution:  # @4 封装本题解法。
    def getValidT9Words(self,num,words):  # @5
        out=[]  # @6
        n=len(num)  # @7
        groups=["abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]  # @8
        for word in words:  # @9
            if len(word)==n:  # @10
                out.append(word)  # @11
        for i in range(n):  # @14
            group=groups[ord(num[i])-ord('2')]  # @15
            write=0  # @16
            for j in range(len(out)):  # @17
                if out[j][i] in group:  # @18
                    out[write]=out[j]  # @19
                    write+=1  # @20
            del out[write:]  # @23
        return out  # @25
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(1<=len(a)<=24 and all('2'<=c<='9' for c in a) and len(words)<=20,"首行输入 1 至 24 个数字 2 至 9，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.getValidT9Words(a,words)
