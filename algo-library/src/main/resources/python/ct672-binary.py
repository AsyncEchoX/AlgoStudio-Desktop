class Solution:  # @4 封装本题解法。
    def numSmallerByFrequency(self,q,words):  # @5
        out = [0]*len(q)  # @6
        n = len(words)  # @7
        a = [0]*n  # @8
        for i in range(n):  # @9
            a[i] = self.visit(words[i])  # @10
        a.sort()  # @12
        for i in range(len(q)):  # @13
            k = self.visit(q[i])  # @14
            l, r = 0, n  # @15
            while l < r:  # @16
                m = (l+r)//2  # @17
                if a[m] <= k:  # @18
                    l = m+1  # @19
                else:  # @20
                    r = m  # @21
            out[i] = n-l  # @24
        return out  # @26
    def visit(self,word):  # @28
        low = 'z'  # @29
        count = 0  # @30
        for c in word:  # @31
            if c < low:  # @32
                low = c  # @33
                count = 0  # @34
            if c == low:  # @36
                count += 1  # @37
        return count  # @40
# %%
def solve(data,s):
    q,w=data.words(),data.words()
    for a in (q,w):
        data.check(1<=len(a)<=20,"每行 1 至 20 项。")
        for t in a:
            data.check(1<=len(t)<=10 and all("a"<=c<="z" for c in t),"每词 1 至 10 个小写字母。")
    return s.numSmallerByFrequency(q,w)
