class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simplifyPath(self, path: str) -> str:  # @5
        out = []  # @6
        i = 0  # @7
        while i < len(path):  # @8
            if path[i] == '/':  # @9
                i += 1  # @10
                continue  # @11
            start = i  # @13
            while i < len(path) and path[i] != '/':  # @14
                i += 1  # @15
            part = path[start:i]  # @17
            if part == ".":  # @18
                continue  # @19
            if part == "..":  # @21
                while len(out) > 0 and out[len(out) - 1] != '/':  # @22
                    out.pop()  # @23
                if len(out) > 0:  # @25
                    out.pop()  # @26
            else:  # @28
                out.append('/')  # @29
                for ch in part:  # @30
                    out.append(ch)  # @31
        return "/" if len(out) == 0 else ''.join(out)  # @35
# %%
def solve(data, s):
    path = data.line()
    data.check(1 <= len(path) and len(path) <= 96, "path 长度应在 1 到 96 之间。")
    for symbol in path:
        data.check(symbol in "/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._- ", "请对照题目限定的字符范围输入。")
    data.check(path[0] == '/', "请输入以斜杠开头的绝对路径。")
    return s.simplifyPath(path)
