class Solution:  # @4 封装解法，每次处理一组独立输入。
    def replaceSpace(self, s: str) -> str:  # @5
        n = len(s)  # @6
        size = n  # @7
        for i in range(0, n):  # @8
            if s[i] == ' ':  # @9
                size += 2  # @10
        out = [' '] * size  # @13
        write = size  # @14
        for i in range(n - 1, -1, -1):  # @15
            if s[i] == ' ':  # @16
                write -= 3  # @17
                out[write + 0] = '%'  # @18
                out[write + 1] = '2'  # @19
                out[write + 2] = '0'  # @20
            else:  # @22
                write -= 1  # @23
                out[write] = s[i]  # @24
        return "".join(out)  # @27
# %%
def solve(data, s):
    a=data.units()
    data.check(len(a)<=64,"文本过长。")
    return data.characters(s.replaceSpace(a))
