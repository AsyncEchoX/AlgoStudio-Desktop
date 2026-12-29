class Solution:  # @4 封装本题解法。
    def countCharacters(self, words, chars):  # @5
        total = 0  # @6
        stock = [0]*26  # @7
        for c in chars:  # @8
            stock[ord(c)-97] += 1  # @9
        for word in words:  # @11
            left = stock.copy()  # @12
            ok = True  # @13
            for c in word:  # @14
                i = ord(c)-97  # @15
                left[i] -= 1  # @16
                if left[i] < 0:  # @17
                    ok = False  # @18
                    break  # @19
            if ok:  # @22
                total += len(word)  # @23
        return total  # @26
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(len(a)<=50 and all('a'<=c<='z' for c in a) and len(words)<=20,"首行长度至多 50，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.countCharacters(words,a)
