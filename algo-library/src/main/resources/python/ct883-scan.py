class Solution:  # @4 封装本题解法。
    def queries(self,book,asks):  # @5
        out = [0]*len(asks)  # @6
        for i in range(len(asks)):  # @7
            word = asks[i]  # @8
            for x in book:  # @9
                if word==x:  # @10
                    out[i] += 1  # @11
        return out  # @15
# %%
def solve(data,s):
    book,asks=data.words(),data.words()
    for seq in (book,asks):
        data.check(len(seq)<=40,"每行至多 40 个词。")
        for x in seq:
            data.check(1<=len(x)<=16 and all('a'<=c<='z' for c in x),"每个单词由 1 至 16 个小写字母组成。")
    return s.queries(book,asks)
