class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findSubstring(self, text: str, words: list[str]) -> list[int]:  # @5
        width = len(words[0])  # @6
        need = {}  # @7
        for word in words:  # @8
            need[word] = need.get(word, 0) + 1  # @9
        answer = []  # @11
        for i in range(len(text) - len(words) * width + 1):  # @12
            count = {}  # @13
            valid = True  # @14
            for j in range(len(words)):  # @15
                pos = i + j * width  # @16
                item = text[pos:pos + width]  # @17
                count[item] = count.get(item, 0) + 1  # @18
                if count[item] > need.get(item, 0):  # @19
                    valid = False  # @20
                    break  # @21
            if valid:  # @24
                answer.append(i)  # @25
        return answer  # @28
# %%
def solve(data, s):
    text = data.line()
    words = data.words()
    data.check(0 <= len(text) and len(text) <= 58, "text 长度应在 0 到 58 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(words) and len(words) <= 8, "请输入 1 至 8 个单词。")
    for token in words:
        data.check((1 <= len(token) and len(token) <= 8) and len(token) == len(words[0]), "单词非空且长度相等，最多 8 个字母。")
        for sym in token:
            data.check('a' <= sym and sym <= 'z', "请使用小写字母。")
    return s.findSubstring(text, words)
