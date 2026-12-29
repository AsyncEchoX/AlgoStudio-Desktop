class Solution:  # @4 封装本题解法。
    def entityParser(self, text):  # @5
        keys = ["&quot;", "&apos;", "&gt;", "&lt;", "&frasl;", "&amp;"]  # @6
        values = list(map(chr, [34, 39, 62, 60, 47, 38]))  # @7
        for j in range(6):  # @8
            key = keys[j]  # @9
            text = text.replace(key, values[j])  # @10
        return text  # @12
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.entityParser(a)
