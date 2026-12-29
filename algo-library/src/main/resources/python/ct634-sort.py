class Solution:  # @4 封装本题解法。
    def countCharacters(self, words, chars):  # @5
        total = 0  # @6
        a = list(chars)  # @7
        a.sort()  # @8
        for word in words:  # @9
            b = list(word)  # @10
            b.sort()  # @11
            j = 0  # @12
            for c in a:  # @13
                if j < len(b) and c == b[j]:  # @14
                    j += 1  # @15
            if j == len(b):  # @18
                total += len(word)  # @19
        return total  # @22
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(len(a)<=50 and all('a'<=c<='z' for c in a) and len(words)<=20,"首行长度至多 50，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.countCharacters(words,a)
