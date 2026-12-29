import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def frequencySort(self, text: str) -> str:  # @5
        freq = [0] * 128  # @6
        for ch in text:  # @7
            freq[ord(ch)] += 1  # @8
        heap = []  # @10
        for code in range(128):  # @11
            if freq[code] > 0:  # @12
                heapq.heappush(heap, [-freq[code], code])  # @13
        out = []  # @16
        size = len(heap)  # @17
        while size > 0:  # @18
            pair = heap[0]  # @19
            heapq.heappop(heap)  # @20
            out.extend(chr(pair[1]) * (-pair[0]))  # @21
            size -= 1  # @22
        return ''.join(out)  # @24
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", "请对照题目限定的字符范围输入。")
    return s.frequencySort(text)
