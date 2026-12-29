class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fullJustify(self, words: list[str], width: int) -> list[str]:  # @5
        answer = []  # @6
        left = 0  # @7
        while left < len(words):  # @8
            right = left  # @9
            letters = 0  # @10
            while right < len(words) and letters + len(words[right]) + right - left <= width:  # @11
                letters += len(words[right])  # @12
                right += 1  # @13
            gaps = right - left - 1  # @15
            spaces = width - letters  # @16
            line = []  # @17
            for i in range(left, right):  # @18
                if i > left:  # @19
                    count = 1  # @20
                    if right < len(words):  # @21
                        count = spaces // gaps  # @22
                        if i - left <= spaces % gaps:  # @23
                            count += 1  # @24
                    line.extend(' ' * count)  # @27
                line.extend(words[i])  # @29
            line.extend(' ' * (width - len(line)))  # @31
            answer.append(''.join(line))  # @32
            left = right  # @33
        return answer  # @35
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
