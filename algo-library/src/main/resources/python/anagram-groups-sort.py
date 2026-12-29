class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def groupAnagrams(self, words: list[str]) -> list[list[str]]:  # @5
        index = {}  # @6
        ans = []  # @7
        for word in words:  # @8
            key = ''.join(sorted(word))  # @9
            if key not in index:  # @10
                index[key] = len(ans)  # @11
                ans.append([])  # @12
            group = index[key]  # @14
            ans[group].append(word)  # @15
        return ans  # @17
# %%
def solve(data, s):
    words = data.words()
    for i in range(len(words)):
        if words[i] == "\"\"":
            words[i] = ""
        data.check(len(words[i]) <= 128, "单词过长。")
        for ch in words[i]:
            data.check('a' <= ch and ch <= 'z', "请输入小写单词。")
    return s.groupAnagrams(words)
