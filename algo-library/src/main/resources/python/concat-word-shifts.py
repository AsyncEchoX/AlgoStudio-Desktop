class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findSubstring(self, text: str, words: list[str]) -> list[int]:  # @5
        width = len(words[0])  # @6
        need = {}  # @7
        for word in words:  # @8
            need[word] = need.get(word, 0) + 1  # @9
        hit = [False] * (len(text))  # @11
        for start in range(width):  # @12
            left = start  # @13
            right = start  # @14
            freq = {}  # @15
            while right + width <= len(text):  # @16
                word = text[right:right + width]  # @17
                right += width  # @18
                if word not in need:  # @19
                    freq.clear()  # @20
                    left = right  # @21
                    continue  # @22
                freq[word] = freq.get(word, 0) + 1  # @24
                while freq[word] > need[word]:  # @25
                    drop = text[left:left + width]  # @26
                    freq[drop] -= 1  # @27
                    left += width  # @28
                if right - left == len(words) * width:  # @30
                    hit[left] = True  # @31
        answer = []  # @35
        for i in range(len(text)):  # @36
            if hit[i]:  # @37
                answer.append(i)  # @38
        return answer  # @41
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
