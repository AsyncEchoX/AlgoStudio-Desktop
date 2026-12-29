class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def rotateString(self, text: str, goal: str) -> bool:  # @5
        n = len(text)  # @6
        if n != len(goal):  # @7
            return False  # @8
        if n == 0:  # @10
            return True  # @11
        prefix = [0] * n  # @13
        for i in range(1, n):  # @14
            j = prefix[i - 1]  # @15
            while j > 0 and goal[i] != goal[j]:  # @16
                j = prefix[j - 1]  # @17
            if goal[i] == goal[j]:  # @19
                j += 1  # @20
            prefix[i] = j  # @22
        matched = 0  # @24
        for p in range(2 * n - 1):  # @25
            ch = text[p % n]  # @26
            while matched > 0 and goal[matched] != ch:  # @27
                matched = prefix[matched - 1]  # @28
            if goal[matched] == ch:  # @30
                matched += 1  # @31
            if matched == n:  # @33
                return True  # @34
        return False  # @37
# %%
def solve(data, s):
    text = data.line()
    goal = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(goal) and len(goal) <= 60, "goal 长度应在 0 到 60 之间。")
    for symbol in goal:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.rotateString(text, goal)
