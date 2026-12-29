class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fullJustify(self, words: list[str], width: int) -> list[str]:  # @5
        result = []  # @6
        start = 0  # @7
        while start < len(words):  # @8
            end = start + 1  # @9
            left = width - len(words[start])  # @10
            while end < len(words) and left > len(words[end]):  # @11
                left -= len(words[end]) + 1  # @12
                end += 1  # @13
            gaps = [0] * (end - start - 1)  # @15
            if len(gaps) > 0 and end < len(words):  # @16
                for i in range(left):  # @17
                    gaps[i % len(gaps)] += 1  # @18
                left = 0  # @20
            line = []  # @22
            line.extend(words[start])  # @23
            for i in range(len(gaps)):  # @24
                line.extend(' ' * (1 + gaps[i]))  # @25
                line.extend(words[start + i + 1])  # @26
            line.extend(' ' * left)  # @28
            result.append(''.join(line))  # @29
            start = end  # @30
        return result  # @32
# %%
def solve(data, s):
    words = data.words()
    width = data.num()
    data.check(1 <= len(words) and len(words) <= 20, "输入 1 至 20 个单词。")
    data.check(1 <= width and width <= 36, "width 取值为 1 至 36。")
    for token in words:
        data.check(1 <= len(token) and len(token) <= width, "每个单词长度应在 1 至行宽之间。")
        for cIn in token:
            data.check(33 <= ord(cIn) and ord(cIn) <= 126, "请使用可打印的非空白英文字符。")
    return s.fullJustify(words, width)
