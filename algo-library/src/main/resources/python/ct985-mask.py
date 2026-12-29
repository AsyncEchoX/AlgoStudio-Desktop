class Solution:  # @4 封装本题解法。
    def queries(self,book,asks):  # @5
        self.buildDict(book)  # @6
        out = []  # @7
        for word in asks:  # @8
            ok = self.search(word)  # @9
            out.append(ok)  # @10
        return out  # @12
    masks = None  # @14
    def buildDict(self,book):  # @15
        self.masks = {}  # @16
        for w in book:  # @17
            for i in range(len(w)):  # @18
                key = w[:i]+"*"+w[i+1:]  # @19
                bit = 1<<(ord(w[i])-ord("a"))  # @20
                self.masks[key] = self.masks.get(key,0)|bit  # @21
    def search(self,w):  # @25
        for i in range(len(w)):  # @26
            key = w[:i]+"*"+w[i+1:]  # @27
            bit = 1<<(ord(w[i])-ord("a"))  # @28
            choices = self.masks.get(key,0)  # @29
            if (choices|bit)!=bit:  # @30
                return True  # @31
        return False  # @34
# %%
def solve(data,s):
    book,asks=data.words(),data.words()
    for seq in (book,asks):
        data.check(len(seq)<=12,"每行至多 12 个词。")
        for x in seq:
            data.check(1<=len(x)<=10 and all('a'<=c<='z' for c in x),"每个单词由 1 至 10 个小写字母组成。")
    data.check(book and len(set(book))==len(book),"字典要求非空且不重复。")
    return s.queries(book,asks)
