class Solution:  # @4 封装本题解法。
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:  # @5
        n = len(words)  # @6
        ans = []  # @7
        dict = set(words)  # @8
        for i in range(0, n):  # @9
            word = words[i]  # @10
            m = len(word)  # @11
            dp = [0] * (m + 1)  # @12
            for r in range(1, m + 1):  # @13
                dp[r] = -1  # @14
                for l in range(0, r):  # @15
                    if dp[l] >= 0:  # @16
                        part = word[l:r]  # @17
                        if part in dict:  # @18
                            dp[r] = max(dp[r], dp[l] + 1)  # @19
            if dp[m] >= 2:  # @24
                ans.append(word)  # @25
        ans.sort()  # @28
        return ans  # @29
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,32)
    for w in a:
        data.range(len(w),1,16)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.findAllConcatenatedWordsInADict(a)
