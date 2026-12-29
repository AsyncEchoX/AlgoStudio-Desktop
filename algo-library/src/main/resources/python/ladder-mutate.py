class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def ladderLength(self, start: str, end: str, words: list[str]) -> int:  # @5
        bank = set()  # @6
        for word in words:  # @7
            bank.add(word)  # @8
        if end not in bank:  # @10
            return 0  # @11
        front = []  # @13
        back = []  # @14
        front.append(start)  # @15
        back.append(end)  # @16
        owner = {}  # @17
        owner[start] = 0  # @18
        owner[end] = 1  # @19
        side = 0  # @20
        moves = 1  # @21
        while len(front) > 0 and len(back) > 0:  # @22
            if len(front) > len(back):  # @23
                tmp = front  # @24
                front = back  # @25
                back = tmp  # @26
                side = 1 - side  # @27
            upcoming = []  # @29
            for src in front:  # @30
                for i in range(len(src)):  # @31
                    for letter in range(26):  # @32
                        ch = chr(letter + 97)  # @33
                        if src[i] == ch:  # @34
                            continue  # @35
                        nxt = src[:i] + str(ch) + src[i + 1:]  # @37
                        if nxt in owner and owner[nxt] != side:  # @38
                            return moves + 1  # @39
                        if nxt in bank and nxt not in owner:  # @41
                            upcoming.append(nxt)  # @42
                            owner[nxt] = side  # @43
            front = upcoming  # @48
            moves += 1  # @49
        return 0  # @51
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
