class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicateLetters(self, text: str) -> str:  # @5
        remaining = [0] * 26  # @6
        used = [False] * 26  # @7
        for ch in text:  # @8
            remaining[ord(ch) - ord('a')] += 1  # @9
        stack = []  # @11
        for ch in text:  # @12
            idx = ord(ch) - ord('a')  # @13
            remaining[idx] -= 1  # @14
            if used[idx]:  # @15
                continue  # @16
            while len(stack) > 0:  # @18
                last = stack[len(stack) - 1]  # @19
                stopPopping = last <= ch or remaining[ord(last) - ord('a')] == 0  # @20
                if stopPopping:  # @21
                    break  # @22
                stack.pop()  # @24
                used[ord(last) - ord('a')] = False  # @25
            stack.append(ch)  # @27
            used[idx] = True  # @28
        return ''.join(stack)  # @30
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.removeDuplicateLetters(text)
