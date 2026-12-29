class Solution:  # @4 封装本题解法。
    def queries(self,book,asks):  # @5
        self.buildDict(book)  # @6
        out = []  # @7
        for word in asks:  # @8
            ok = self.search(word)  # @9
            out.append(ok)  # @10
        return out  # @12
    words = None  # @14
    def buildDict(self,book):  # @15
        self.words = list(book)  # @16
    def search(self,w):  # @18
        for x in self.words:  # @19
            if len(x)==len(w):  # @20
                diff = 0  # @21
                for i in range(len(w)):  # @22
                    if w[i]!=x[i]:  # @23
                        diff += 1  # @24
                        if diff>1:  # @25
                            break  # @26
                if diff==1:  # @30
                    return True  # @31
        return False  # @35
# %%
def solve(data,s):
    book,asks=data.words(),data.words()
    for seq in (book,asks):
        data.check(len(seq)<=12,"每行至多 12 个词。")
        for x in seq:
            data.check(1<=len(x)<=10 and all('a'<=c<='z' for c in x),"每个单词由 1 至 10 个小写字母组成。")
    data.check(book and len(set(book))==len(book),"字典要求非空且不重复。")
    return s.queries(book,asks)
