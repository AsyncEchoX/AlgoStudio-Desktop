class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def commonChars(self, words: list[str]) -> list[str]:  # @5
        common = [0] * 26  # @6
        for ch in words[0]:  # @7
            common[ord(ch) - ord('a')] += 1  # @8
        for i in range(1, len(words)):  # @10
            freq = [0] * 26  # @11
            for ch in words[i]:  # @12
                freq[ord(ch) - ord('a')] += 1  # @13
            for j in range(26):  # @15
                common[j] = min(common[j], freq[j])  # @16
        result = []  # @19
        for code in range(26):  # @20
            for j in range(common[code]):  # @21
                result.append(str(chr(ord('a') + code)))  # @22
        return result  # @25
# %%
def solve(data, s):
    words = data.words()
    data.check(1 <= len(words) and len(words) <= 10, "请输入 1 至 10 个单词。")
    for wordIn in words:
        data.check(1 <= len(wordIn) and len(wordIn) <= 20, "单词的长度在 1 至 20 之间。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "单词只含小写英文字母。")
    return s.commonChars(words)
