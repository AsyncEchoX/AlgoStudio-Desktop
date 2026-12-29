import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reorganizeString(self, text: str) -> str:  # @5
        n = len(text)  # @6
        counts = [0] * 26  # @7
        for ch in text:  # @8
            counts[ord(ch) - ord('a')] += 1  # @9
        heap = []  # @11
        for code in range(26):  # @12
            if counts[code] > 0:  # @13
                heapq.heappush(heap, [-counts[code], code])  # @14
        last = -1  # @17
        out = []  # @18
        while len(heap) > 0:  # @19
            pair = heap[0]  # @20
            heapq.heappop(heap)  # @21
            code = pair[1]  # @22
            out.append(chr(ord('a') + code))  # @23
            counts[code] -= 1  # @24
            if last >= 0 and counts[last] > 0:  # @25
                heapq.heappush(heap, [-counts[last], last])  # @26
            last = code  # @28
        if len(out) != n:  # @30
            return ""  # @31
        return ''.join(out)  # @33
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 50, "text 长度应在 1 到 50 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.reorganizeString(text)
