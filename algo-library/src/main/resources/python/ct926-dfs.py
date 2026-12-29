class Solution:  # @4 封装本题解法。
    def maxLength(self,words):  # @5
        best = self.visit(words,0,"")  # @6
        return best  # @7
    def visit(self,words,i,text):  # @9
        if i==len(words):  # @10
            return len(text)  # @11
        best = self.visit(words,i+1,text)  # @13
        nxt = text+words[i]  # @14
        unique = len(set(nxt))  # @15
        if unique==len(nxt):  # @16
            take = self.visit(words,i+1,nxt)  # @17
            best = max(best,take)  # @18
        return best  # @20
# %%
def solve(data,s):
    a=data.words()
    data.check(1<=len(a)<=7,"课堂输入 1 至 7 个单词。")
    for x in a:
        data.check(1<=len(x)<=12 and all("a"<=v<="z" for v in x),"每词 1 至 12 个小写字母。")
    return s.maxLength(a)
