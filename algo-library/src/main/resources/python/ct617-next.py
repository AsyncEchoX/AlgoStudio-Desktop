class Solution:  # @4 封装本题解法。
    def findLongestWord(self, s, words):  # @5
        best = ""  # @6
        n = len(s)  # @7
        next = [[0]*26 for _ in range(n+1)]  # @8
        next[n] = [n]*26  # @9
        for i in range(n - 1, -1, -1):  # @10
            next[i] = next[i + 1].copy()  # @11
            next[i][ord(s[i]) - ord('a')] = i  # @12
        for word in words:  # @14
            j = pos = 0  # @15
            for c in word:  # @16
                hit = next[pos][ord(c) - ord('a')]  # @17
                if hit == n:  # @18
                    break  # @19
                pos = hit + 1  # @21
                j += 1  # @22
            if j == len(word) and (len(word) > len(best) or len(word) == len(best) and word < best):  # @24
                best = word  # @25
        return best  # @28
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(len(a)<=50 and all('a'<=c<='z' for c in a) and len(words)<=20,"首行长度至多 50，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.findLongestWord(a,words)
