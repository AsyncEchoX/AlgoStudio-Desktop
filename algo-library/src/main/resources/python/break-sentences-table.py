class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def wordBreak(self, text: str, words: list[str]) -> list[str]:  # @5
        bank = set()  # @6
        for word in words:  # @7
            bank.add(word)  # @8
        n = len(text)  # @10
        dp = []  # @11
        for i in range(n + 1):  # @12
            dp.append([])  # @13
        dp[n].append("")  # @15
        for i in range(n - 1, -1, -1):  # @16
            for j in range(i + 1, n + 1):  # @17
                token = text[i:j]  # @18
                if token in bank:  # @19
                    for tail in dp[j]:  # @20
                        line = token if len(tail) == 0 else token + " " + tail  # @21
                        dp[i].append(line)  # @22
        return dp[0]  # @27
# %%
def solve(data, s):
    text = data.line()
    words = data.words()
    data.check(1 <= len(text) and len(text) <= 10, "text 长度应在 1 到 10 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(words) and len(words) <= 14, "请输入 1 至 14 个小写单词。")
    for wIn in words:
        data.check(1 <= len(wIn) and len(wIn) <= 12, "每个词的长度应在 1 至 12 之间。")
        for ch in wIn:
            data.check('a' <= ch and ch <= 'z', "只接受小写英文字母。")
    return s.wordBreak(text, words)
