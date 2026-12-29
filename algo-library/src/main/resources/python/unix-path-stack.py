class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simplifyPath(self, path: str) -> str:  # @5
        parts = path.split("/")  # @6
        stack = []  # @7
        for part in parts:  # @8
            ignored = part == "" or part == "."  # @9
            if ignored:  # @10
                continue  # @11
            if part == "..":  # @13
                if len(stack) > 0:  # @14
                    stack.pop()  # @15
            else:  # @17
                stack.append(part)  # @18
        return "/" + "/".join(stack)  # @21
# %%
def solve(data, s):
    path = data.line()
    data.check(1 <= len(path) and len(path) <= 96, "path 长度应在 1 到 96 之间。")
    for symbol in path:
        data.check(symbol in "/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._- ", "请对照题目限定的字符范围输入。")
    data.check(path[0] == '/', "请输入以斜杠开头的绝对路径。")
    return s.simplifyPath(path)
