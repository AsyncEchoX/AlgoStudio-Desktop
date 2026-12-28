class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.dummy = Solution.Node(0)  # @12
        self.tail = Solution.Node(0)  # @13
        self.size = 0  # @14
        self.command = 0  # @15
        self.lastFound = -1  # @16

    class Node:  # @5
        def __init__(self, x: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @7
            self.prev = None  # @8
            self.val = x  # @9

    def edit(self, initial: list[int], operations: list[list[str]]) -> list[int]:  # @18
        self.size = 0  # @19
        self.command = 0  # @20
        self.lastFound = -1  # @21
        self.dummy.next = self.tail  # @22
        self.tail.prev = self.dummy  # @23
        last = self.dummy  # @24
        for x in initial:  # @25
            node = Solution.Node(x)  # @26
            node.next = self.tail  # @27
            node.prev = last  # @28
            self.tail.prev = node  # @29
            last.next = node  # @30
            last = node  # @31
            self.size += 1  # @32
        for op in operations:  # @34
            self.command += 1  # @35
            name = op[0]  # @36
            if name == 'head' and len(op) == 2:  # @37
                self.insert(0, self.number(op[1]))  # @38
            elif name == 'tail' and len(op) == 2:  # @39
                self.insert(self.size, self.number(op[1]))  # @40
            elif name == 'insert' and len(op) == 3:  # @41
                self.insert(self.number(op[1]), self.number(op[2]))  # @42
            elif name == 'remove' and len(op) == 2:  # @43
                self.remove(self.number(op[1]))  # @44
            elif name == 'find' and len(op) == 2:  # @45
                self.lastFound = self.find(self.number(op[1]))  # @46
            elif name == 'reverse' and len(op) == 1:  # @47
                self.reverse()  # @48
            else:  # @49
                raise ValueError('第 ' + str(self.command) + ' 条操作格式错误，请检查操作名和参数个数。')  # @50
        result = []  # @53
        p = self.dummy.next  # @- 把右侧计算结果保存到 p。
        while p is not self.tail:  # @54
            result.append(p.val)  # @- 将新元素追加到 result 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return result  # @55

    def number(self, s: str) -> int:  # @58
        try:  # @59
            return int(s)  # @60
        except ValueError:  # @61
            raise ValueError('第 ' + str(self.command) + ' 条操作需要 32 位整数。')  # @62

    def before(self, i: int):  # @66
        if i > self.size // 2:  # @67
            p = self.tail.prev  # @68
            for j in range(self.size, i, -1):  # @69
                p = p.prev  # @70
            return p  # @72
        p = self.dummy  # @74
        for j in range(i):  # @75
            p = p.next  # @76
        return p  # @78

    def insert(self, i: int, value: int) -> None:  # @81
        if i < 0 or i > self.size:  # @82
            raise ValueError('第 ' + str(self.command) + ' 条操作的插入下标应在 0 至 ' + str(self.size) + ' 之间。')  # @- 指出发生异常的操作及其具体原因。
        if self.size >= 64:  # @83
            raise ValueError('第 ' + str(self.command) + ' 条操作会超过 64 项。')  # @- 指出发生异常的操作及其具体原因。
        left = self.before(i)  # @84
        right = left.next  # @85
        node = Solution.Node(value)  # @86
        node.next = right  # @87
        node.prev = left  # @88
        left.next = node  # @89
        right.prev = node  # @90
        self.size += 1  # @91
        return  # @92

    def remove(self, i: int) -> None:  # @95
        if self.size == 0:  # @96
            raise ValueError('第 ' + str(self.command) + ' 条操作不能从空表删除节点。')  # @- 指出发生异常的操作及其具体原因。
        if i < 0 or i >= self.size:  # @97
            raise ValueError('第 ' + str(self.command) + ' 条操作的删除下标应在 0 至 ' + str((self.size - 1)) + ' 之间。')  # @- 指出发生异常的操作及其具体原因。
        left = self.before(i)  # @98
        victim = left.next  # @99
        right = victim.next  # @100
        left.next = right  # @101
        right.prev = left  # @102
        victim.prev = None  # @103
        victim.next = None  # @104
        self.size -= 1  # @105
        return  # @106

    def find(self, value: int) -> int:  # @109
        p = self.dummy.next  # @110
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while p is not self.tail:  # @111
            if p.val == value:  # @112
                return i  # @113
            p = p.next  # @115
            i += 1  # @- 更新 i，供下一步使用。
        return -1  # @117

    def reverse(self) -> None:  # @120
        first = self.dummy.next  # @121
        prev = self.tail  # @122
        cur = self.dummy.next  # @123
        while cur is not self.tail:  # @124
            next = cur.next  # @125
            cur.next = prev  # @126
            cur.prev = next  # @127
            prev = cur  # @128
            cur = next  # @129
        self.dummy.next = prev  # @131
        if prev is not self.tail:  # @132
            prev.prev = self.dummy  # @133
        self.tail.prev = self.dummy if first is self.tail else first  # @135
        return  # @136
# %%
def solve(data, s):
    return s.edit(data.initial(), data.operations())
