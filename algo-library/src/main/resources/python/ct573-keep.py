class Solution:  # @4 封装解法，每次处理一组独立输入。
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:  # @5
        n = len(products)  # @6
        out = []  # @7
        prefix = ""  # @8
        for c in searchWord:  # @9
            prefix += c  # @10
            row = []  # @11
            for x in products:  # @12
                if x.startswith(prefix):  # @13
                    row.append(x)  # @14
                    row.sort()  # @15
                    if len(row) > 3:  # @16
                        row.pop()  # @17
            out.append(row)  # @21
        return out  # @23
# %%
def solve(data, s):
    a, word = data.words(), data.line()
    data.range(len(a), 1, 24)
    data.check(len(a) == len(set(a)), "商品名应互异。")
    for x in a + [word]:
        data.check(1 <= len(x) <= 12 and all('a' <= c <= 'z' for c in x), "请输入 1 至 12 个小写字母。")
    return s.suggestedProducts(a, word)
