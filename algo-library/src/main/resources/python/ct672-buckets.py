class Solution:  # @4 封装本题解法。
    def numSmallerByFrequency(self,q,words):  # @5
        out = [0]*len(q)  # @6
        bins = [0]*12  # @7
        for w in words:  # @8
            f = self.visit(w)  # @9
            bins[f] += 1  # @10
        for i in range(10,0,-1):  # @12
            bins[i] += bins[i+1]  # @13
        for i in range(len(q)):  # @15
            k = self.visit(q[i])  # @16
            out[i] = bins[k+1]  # @17
        return out  # @19
    def visit(self,word):  # @21
        low = 'z'  # @22
        count = 0  # @23
        for c in word:  # @24
            if c < low:  # @25
                low = c  # @26
                count = 0  # @27
            if c == low:  # @29
                count += 1  # @30
        return count  # @33
# %%
def solve(data,s):
    q,w=data.words(),data.words()
    for a in (q,w):
        data.check(1<=len(a)<=20,"每行 1 至 20 项。")
        for t in a:
            data.check(1<=len(t)<=10 and all("a"<=c<="z" for c in t),"每词 1 至 10 个小写字母。")
    return s.numSmallerByFrequency(q,w)
