class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeInvalidParentheses(self, text: str) -> list[str]:  # @5
        level = []  # @6
        level.append(text)  # @7
        ans = []  # @8
        while len(level) > 0:  # @9
            for word in level:  # @10
                balance = 0  # @11
                for ch in word:  # @12
                    if ch == '(':  # @13
                        balance += 1  # @14
                    if ch == ')':  # @16
                        balance -= 1  # @17
                    if balance < 0:  # @19
                        break  # @20
                if balance == 0:  # @23
                    ans.append(word)  # @24
            if len(ans) > 0:  # @27
                ans.sort()  # @28
                return ans  # @29
            following = []  # @31
            seen = set()  # @32
            for word in level:  # @33
                for i in range(len(word)):  # @34
                    if word[i] != '(' and word[i] != ')':  # @35
                        continue  # @36
                    if i > 0 and word[i] == word[i - 1]:  # @38
                        continue  # @39
                    child = word[:i] + word[i + 1:]  # @41
                    if child not in seen:  # @42
                        seen.add(child)  # @43
                        following.append(child)  # @44
            level = following  # @48
        return ans  # @50
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 13, "text 长度应在 0 到 13 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz()", "请对照题目限定的字符范围输入。")
    values=s.removeInvalidParentheses(text)
    return ["空串"] if values == [""] else values
