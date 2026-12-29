class Solution:  # @4 封装解法，每次处理一组独立输入。
    def replaceSpace(self, s: str) -> str:  # @5
        n = len(s)  # @6
        out = []  # @7
        for i in range(0, n):  # @8
            if s[i] == ' ':  # @9
                out.append("%20")  # @10
            else:  # @12
                out.append(s[i])  # @13
        return "".join(out)  # @16
# %%
def solve(data, s):
    a=data.units()
    data.check(len(a)<=64,"文本过长。")
    return data.characters(s.replaceSpace(a))
