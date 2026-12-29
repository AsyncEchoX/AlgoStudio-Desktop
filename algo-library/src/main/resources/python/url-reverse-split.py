class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseWords(self, url: str) -> str:  # @5
        sep = "%20"  # @6
        chunks = url.split(sep)  # @7
        parts = []  # @8
        for token in chunks:  # @9
            if len(token) > 0:  # @10
                parts.append(token)  # @11
        parts.reverse()  # @14
        return sep.join(parts)  # @15
# %%
def solve(data, s):
    url = data.units()
    data.check(0 <= len(url) and len(url) <= 80, "url 长度应在 0 到 80 之间。")
    return data.characters(s.reverseWords(url))
