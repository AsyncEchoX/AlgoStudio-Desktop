from collections import deque  # @- 导入本题使用的标准库工具。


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
        queue = deque()  # @17
        queue.append(start)  # @18
        blocked.add(start)  # @19
        moves = 0  # @20
        while len(queue) > 0:  # @21
            size = len(queue)  # @22
            for k in range(size):  # @23
                state = queue[0]  # @24
                queue.popleft()  # @25
                for i in range(4):  # @26
                    for way in range(2):  # @27
                        delta = 1 if way == 0 else 9  # @28
                        value = (int(state[i]) + delta) % 10  # @29
                        nxt = state[:i] + str(value) + state[i + 1:]  # @30
                        if nxt == target:  # @31
                            return moves + 1  # @32
                        if nxt not in blocked:  # @34
                            blocked.add(nxt)  # @35
                            queue.append(nxt)  # @36
            moves += 1  # @41
        return -1  # @43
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
