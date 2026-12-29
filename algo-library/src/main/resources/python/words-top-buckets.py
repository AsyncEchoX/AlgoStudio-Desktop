class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def topKFrequent(self, words: list[str], k: int) -> list[str]:  # @5
        freq = {}  # @6
        uniqueWords = []  # @7
        for word in words:  # @8
            if word not in freq:  # @9
                uniqueWords.append(word)  # @10
                freq[word] = 0  # @11
            freq[word] += 1  # @13
        buckets = []  # @15
        for i in range(len(words) + 1):  # @16
            buckets.append([])  # @17
        for word in uniqueWords:  # @19
            buckets[freq[word]].append(word)  # @20
        ans = []  # @22
        for i in range(len(words), 0, -1):  # @23
            buckets[i].sort()  # @24
            for word in buckets[i]:  # @25
                if len(ans) == k:  # @26
                    return ans  # @27
                ans.append(word)  # @29
        return ans  # @32
# %%
def solve(data, s):
    words = data.words()
    k = data.num()
    data.check(len(words) <= 45, "最多输入 45 个单词。")
    unique = set()
    for wordIn in words:
        data.check(1 <= len(wordIn) and len(wordIn) <= 16, "单词最长为 16 个字母。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "仅输入小写英文字母。")
        unique.add(wordIn)
    data.check(0 <= k and k <= len(unique), "k 应在 0 到不同单词数量之间。")
    return s.topKFrequent(words, k)
