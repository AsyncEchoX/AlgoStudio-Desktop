from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def ladderLength(self, start: str, end: str, words: list[str]) -> int:  # @5
        seen = set()  # @6
        queue = deque()  # @7
        queue.append(start)  # @8
        seen.add(start)  # @9
        moves = 1  # @10
        while len(queue) > 0:  # @11
            width = len(queue)  # @12
            for i in range(width):  # @13
                cur = queue[0]  # @14
                queue.popleft()  # @15
                for word in words:  # @16
                    if word in seen:  # @17
                        continue  # @18
                    diff = 0  # @20
                    for j in range(len(cur)):  # @21
                        if cur[j] != word[j]:  # @22
                            diff += 1  # @23
                    if diff == 1:  # @26
                        if word == end:  # @27
                            return moves + 1  # @28
                        queue.append(word)  # @30
                        seen.add(word)  # @31
            moves += 1  # @35
        return 0  # @37
# %%
def solve(data, s):
    start = data.line()
    end = data.line()
    words = data.words()
    data.check(1 <= len(start) and len(start) <= 6, "start 长度应在 1 到 6 之间。")
    for symbol in start:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(end) and len(end) <= 6, "end 长度应在 1 到 6 之间。")
    for symbol in end:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(len(start) == len(end) and start != end, "起点终点应等长且不同。")
    data.check(len(words) <= 18, "最多 18 个候选词。")
    for wIn in words:
        data.check(len(wIn) == len(start), "词长必须与起点一致。")
        for cIn in wIn:
            data.check('a' <= cIn and cIn <= 'z', "仅支持小写字母。")
    return s.ladderLength(start, end, words)
