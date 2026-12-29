class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseWords(self, url: str) -> str:  # @5
        sep = "%20"  # @6
        parts = []  # @7
        end = len(url)  # @8
        p = end  # @9
        while p >= 3:  # @10
            if url[p - 3:p] == sep:  # @11
                if p < end:  # @12
                    parts.append(url[p:end])  # @13
                p -= 3  # @15
                end = p  # @16
            else:  # @17
                p -= 1  # @18
        if end > 0:  # @21
            parts.append(url[:end])  # @22
        return sep.join(parts)  # @24
# %%
def solve(data, s):
    url = data.units()
    data.check(0 <= len(url) and len(url) <= 80, "url 长度应在 0 到 80 之间。")
    return data.characters(s.reverseWords(url))
