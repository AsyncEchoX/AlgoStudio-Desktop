class Solution:  # @4 封装本题解法。
    def entityParser(self, text):  # @5
        keys = ["&quot;", "&apos;", "&gt;", "&lt;", "&frasl;", "&amp;"]  # @6
        values = list(map(chr, [34, 39, 62, 60, 47, 38]))  # @7
        out = []  # @8
        i = 0  # @9
        while i < len(text):  # @10
            j = 0  # @11
            while j < 6 and not text.startswith(keys[j], i):  # @12
                j += 1  # @13
            if j < 6:  # @15
                out.append(values[j])  # @16
                i += len(keys[j])  # @17
            else:  # @18
                out.append(text[i])  # @19
                i += 1  # @20
        return "".join(out)  # @23
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.entityParser(a)
