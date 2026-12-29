class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def permutation(self, text: str) -> list[str]:  # @5
        letters = list(text)  # @6
        letters.sort()  # @7
        used = [False] * (len(text))  # @8
        path = []  # @9
        result = []  # @10
        self.arrange(letters, used, path, result)  # @11
        return result  # @12

    def arrange(self, letters: list[str], used: list[bool], path: list[str], result: list[str]) -> None:  # @15
        if len(path) == len(letters):  # @16
            result.append(''.join(path))  # @17
            return  # @18
        for i in range(len(letters)):  # @20
            if used[i]:  # @21
                continue  # @22
            if i > 0 and letters[i] == letters[i - 1] and not used[i - 1]:  # @24
                continue  # @25
            used[i] = True  # @27
            path.append(letters[i])  # @28
            self.arrange(letters, used, path, result)  # @29
            path.pop()  # @30
            used[i] = False  # @31
        return  # @33
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 6, "text 长度应在 1 到 6 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.permutation(text)
