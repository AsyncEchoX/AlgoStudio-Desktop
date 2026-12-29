class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def wordBreak(self, text: str, words: list[str]) -> list[str]:  # @5
        bank = set()  # @6
        for word in words:  # @7
            bank.add(word)  # @8
        n = len(text)  # @10
        edges = []  # @11
        for i in range(n + 1):  # @12
            edges.append([])  # @13
        for i in range(n - 1, -1, -1):  # @15
            for j in range(i + 1, n + 1):  # @16
                if (j == n or len(edges[j]) > 0) and text[i:j] in bank:  # @17
                    edges[i].append(j)  # @18
        path = []  # @22
        result = []  # @23
        self.collect(text, edges, 0, path, result)  # @24
        return result  # @25

    def collect(self, text: str, edges: list[list[int]], pos: int, path: list[str], result: list[str]) -> None:  # @28
        if pos == len(text):  # @29
            sentence = " ".join(path)  # @30
            result.append(sentence)  # @31
            return  # @32
        for end in edges[pos]:  # @34
            path.append(text[pos:end])  # @35
            self.collect(text, edges, end, path, result)  # @36
            path.pop()  # @37
        return  # @39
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
