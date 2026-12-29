class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def rotateString(self, text: str, goal: str) -> bool:  # @5
        n = len(text)  # @6
        if n != len(goal):  # @7
            return False  # @8
        if n == 0:  # @10
            return True  # @11
        for offset in range(n):  # @13
            i = 0  # @14
            while i < n and text[(offset + i) % n] == goal[i]:  # @15
                i += 1  # @16
            if i == n:  # @18
                return True  # @19
        return False  # @22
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
