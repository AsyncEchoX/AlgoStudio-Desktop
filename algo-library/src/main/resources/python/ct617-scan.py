class Solution:  # @4 封装本题解法。
    def findLongestWord(self, s, words):  # @5
        best = ""  # @6
        for word in words:  # @7
            j = 0  # @8
            for c in s:  # @9
                if j < len(word) and c == word[j]:  # @10
                    j += 1  # @11
            if j == len(word) and (len(word) > len(best) or len(word) == len(best) and word < best):  # @14
                best = word  # @15
        return best  # @18
# %%
def solve(data,s):
    a=data.line()
    words=data.words()
    data.check(len(a)<=50 and all('a'<=c<='z' for c in a) and len(words)<=20,"首行长度至多 50，词数至多 20。")
    for w in words:
        data.check(1<=len(w)<=24 and all('a'<=c<='z' for c in w),"单词为 1 至 24 个小写字母。")
    return s.findLongestWord(a,words)
