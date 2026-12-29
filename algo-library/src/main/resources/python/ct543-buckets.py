class Solution:  # @4 封装解法，每次处理一组独立输入。
    def customSortString(self, order: str, s: str) -> str:  # @5
        freq = [0] * (26)  # @6
        for c in s:  # @7
            freq[ord(c) - ord('a')] += 1  # @8
        sequence = order + "abcdefghijklmnopqrstuvwxyz"  # @10
        out = []  # @11
        for c in sequence:  # @12
            x = ord(c) - ord('a')  # @13
            while freq[x] > 0:  # @14
                out.append(c)  # @15
                freq[x] -= 1  # @16
        return ''.join(out)  # @19
# %%
def solve(data, s):
    order, text = data.line(), data.line()
    data.range(len(order), 1, 26)
    data.range(len(text), 1, 48)
    data.check(all('a' <= c <= 'z' for c in order + text), "需要小写字母。")
    data.check(len(set(order)) == len(order), "顺序串中不能有重复字母。")
    return s.customSortString(order, text)
