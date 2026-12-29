class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def openLock(self, deadends: list[str], target: str) -> int:  # @5
        blocked = set()  # @6
        for code in deadends:  # @7
            blocked.add(code)  # @8
        start = "0000"  # @10
        if start in blocked or target in blocked:  # @11
            return -1  # @12
        if target == start:  # @14
            return 0  # @15
        front = []  # @17
        back = []  # @18
        front.append(start)  # @19
        back.append(target)  # @20
        origin = {}  # @21
        origin[start] = 0  # @22
        origin[target] = 1  # @23
        side = 0  # @24
        blocked.add(start)  # @25
        blocked.add(target)  # @26
        moves = 0  # @27
        while len(front) > 0 and len(back) > 0:  # @28
            if len(front) > len(back):  # @29
                tmp = front  # @30
                front = back  # @31
                back = tmp  # @32
                side = 1 - side  # @33
            upcoming = []  # @35
            for state in front:  # @36
                for i in range(4):  # @37
                    for way in range(2):  # @38
                        delta = 1 if way == 0 else 9  # @39
                        digitValue = (int(state[i]) + delta) % 10  # @40
                        nxt = state[:i] + str(digitValue) + state[i + 1:]  # @41
                        if nxt in origin and origin[nxt] != side:  # @42
                            return moves + 1  # @43
                        if nxt not in blocked:  # @45
                            blocked.add(nxt)  # @46
                            origin[nxt] = side  # @47
                            upcoming.append(nxt)  # @48
            front = upcoming  # @53
            moves += 1  # @54
        return -1  # @56
# %%
def solve(data, s):
    deadends = data.words()
    target = data.line()
    data.check(len(deadends) <= 48, "禁用列表最多 48 个。")
    data.check(4 <= len(target) and len(target) <= 4, "target 长度应在 4 到 4 之间。")
    for symbol in target:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    for code in deadends:
        data.check(len(code) == 4, "禁用密码必须恰好四位。")
        for cIn in code:
            data.check(('0' <= cIn <= '9'), "禁用密码必须全部是数字。")
    return s.openLock(deadends, target)
