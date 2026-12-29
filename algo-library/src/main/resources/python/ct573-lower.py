class Solution:  # @4 封装解法，每次处理一组独立输入。
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:  # @5
        n = len(products)  # @6
        a = products.copy()  # @7
        a.sort()  # @8
        out = []  # @9
        prefix = ""  # @10
        for c in searchWord:  # @11
            prefix += c  # @12
            row = []  # @13
            lo = 0  # @14
            hi = n  # @15
            while lo < hi:  # @16
                mid = (lo + hi) // 2  # @17
                if a[mid] < prefix:  # @18
                    lo = mid + 1  # @19
                else:  # @21
                    hi = mid  # @22
            while lo < n and len(row) < 3:  # @25
                if not a[lo].startswith(prefix):  # @26
                    break  # @27
                row.append(a[lo])  # @29
                lo += 1  # @30
            out.append(row)  # @32
        return out  # @34
# %%
def solve(data, s):
    a, word = data.words(), data.line()
    data.range(len(a), 1, 24)
    data.check(len(a) == len(set(a)), "商品名应互异。")
    for x in a + [word]:
        data.check(1 <= len(x) <= 12 and all('a' <= c <= 'z' for c in x), "请输入 1 至 12 个小写字母。")
    return s.suggestedProducts(a, word)
