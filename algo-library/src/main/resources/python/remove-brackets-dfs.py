class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeInvalidParentheses(self, text: str) -> list[str]:  # @5
        left = 0  # @6
        right = 0  # @7
        for ch in text:  # @8
            if ch == '(':  # @9
                left += 1  # @10
            if ch == ')':  # @12
                if left > 0:  # @13
                    left -= 1  # @14
                else:  # @15
                    right += 1  # @16
        ans = []  # @20
        seen = set()  # @21
        self.build(text, 0, left, right, 0, "", seen, ans)  # @22
        ans.sort()  # @23
        return ans  # @24

    def build(self, text: str, pos: int, left: int, right: int, balance: int, path: str, seen: set[str], ans: list[str]) -> None:  # @27
        if len(text) - pos < left + right + balance:  # @28
            return  # @29
        if pos == len(text):  # @31
            if left == 0 and right == 0 and balance == 0 and path not in seen:  # @32
                seen.add(path)  # @33
                ans.append(path)  # @34
            return  # @36
        ch = text[pos]  # @38
        if ch == '(':  # @39
            if left > 0:  # @40
                self.build(text, pos + 1, left - 1, right, balance, path, seen, ans)  # @41
            self.build(text, pos + 1, left, right, balance + 1, path + ch, seen, ans)  # @43
            return  # @44
        if ch == ')':  # @46
            if right > 0:  # @47
                self.build(text, pos + 1, left, right - 1, balance, path, seen, ans)  # @48
            if balance > 0:  # @50
                self.build(text, pos + 1, left, right, balance - 1, path + ch, seen, ans)  # @51
            return  # @53
        self.build(text, pos + 1, left, right, balance, path + ch, seen, ans)  # @55
        return  # @56
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 13, "text 长度应在 0 到 13 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz()", "请对照题目限定的字符范围输入。")
    values=s.removeInvalidParentheses(text)
    return ["空串"] if values == [""] else values
