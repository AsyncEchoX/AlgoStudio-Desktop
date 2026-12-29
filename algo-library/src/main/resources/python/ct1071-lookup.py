class Solution:  # @4 封装本题解法。
    def getValidT9Words(self,num,words):  # @5
        out=[]  # @6
        n=len(num)  # @7
        keys="22233344455566677778889999"  # @8
        for word in words:  # @9
            if len(word)==n:  # @10
                i=0  # @11
                while i<n:  # @12
                    code=ord(word[i])-ord('a')  # @13
                    if keys[code]!=num[i]:  # @14
                        break  # @15
                    i+=1  # @17
                if i==n:  # @19
                    out.append(word)  # @20
        return out  # @24
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(1<=len(a)<=24 and all('2'<=c<='9' for c in a) and len(words)<=20,"首行输入 1 至 24 个数字 2 至 9，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.getValidT9Words(a,words)
