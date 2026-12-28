class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.dummy = Solution.Node(0)  # @11
        self.size = 0  # @12
        self.command = 0  # @13
        self.lastFound = -1  # @14

    class Node:  # @5
        def __init__(self, x: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @7
            self.val = x  # @8

    def edit(self, initial: list[int], operations: list[list[str]]) -> list[int]:  # @16
        self.size = 0  # @17
        self.command = 0  # @18
        self.lastFound = -1  # @19
        self.dummy.next = self.dummy  # @20
        last = self.dummy  # @21
        for x in initial:  # @22
            node = Solution.Node(x)  # @23
            node.next = self.dummy  # @24
            last.next = node  # @25
            last = node  # @26
            self.size += 1  # @27
        for op in operations:  # @29
            self.command += 1  # @30
            name = op[0]  # @31
            if name == 'head' and len(op) == 2:  # @32
                self.insert(0, self.number(op[1]))  # @33
            elif name == 'tail' and len(op) == 2:  # @34
                self.insert(self.size, self.number(op[1]))  # @35
            elif name == 'insert' and len(op) == 3:  # @36
                self.insert(self.number(op[1]), self.number(op[2]))  # @37
            elif name == 'remove' and len(op) == 2:  # @38
                self.remove(self.number(op[1]))  # @39
            elif name == 'find' and len(op) == 2:  # @40
                self.lastFound = self.find(self.number(op[1]))  # @41
            elif name == 'reverse' and len(op) == 1:  # @42
                self.reverse()  # @43
            else:  # @44
                raise ValueError('第 ' + str(self.command) + ' 条操作格式错误，请检查操作名和参数个数。')  # @45
        result = []  # @48
        p = self.dummy.next  # @- 把右侧计算结果保存到 p。
        while p is not self.dummy:  # @49
            result.append(p.val)  # @- 将新元素追加到 result 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return result  # @50

    def number(self, s: str) -> int:  # @53
        try:  # @54
            return int(s)  # @55
        except ValueError:  # @56
            raise ValueError('第 ' + str(self.command) + ' 条操作需要 32 位整数。')  # @57

    def before(self, i: int):  # @61
        p = self.dummy  # @62
        for j in range(i):  # @63
            p = p.next  # @64
        return p  # @66

    def insert(self, i: int, value: int) -> None:  # @69
        if i < 0 or i > self.size:  # @70
            raise ValueError('第 ' + str(self.command) + ' 条操作的插入下标应在 0 至 ' + str(self.size) + ' 之间。')  # @- 指出发生异常的操作及其具体原因。
        if self.size >= 64:  # @71
            raise ValueError('第 ' + str(self.command) + ' 条操作会超过 64 项。')  # @- 指出发生异常的操作及其具体原因。
        left = self.before(i)  # @72
        right = left.next  # @73
        node = Solution.Node(value)  # @74
        node.next = right  # @75
        left.next = node  # @76
        self.size += 1  # @77
        return  # @78

    def remove(self, i: int) -> None:  # @81
        if self.size == 0:  # @82
            raise ValueError('第 ' + str(self.command) + ' 条操作不能从空表删除节点。')  # @- 指出发生异常的操作及其具体原因。
        if i < 0 or i >= self.size:  # @83
            raise ValueError('第 ' + str(self.command) + ' 条操作的删除下标应在 0 至 ' + str((self.size - 1)) + ' 之间。')  # @- 指出发生异常的操作及其具体原因。
        left = self.before(i)  # @84
        victim = left.next  # @85
        right = victim.next  # @86
        left.next = right  # @87
        victim.next = None  # @88
        self.size -= 1  # @89
        return  # @90

    def find(self, value: int) -> int:  # @93
        p = self.dummy.next  # @94
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while p is not self.dummy:  # @95
            if p.val == value:  # @96
                return i  # @97
            p = p.next  # @99
            i += 1  # @- 更新 i，供下一步使用。
        return -1  # @101

    def reverse(self) -> None:  # @104
        prev = self.dummy  # @105
        cur = self.dummy.next  # @106
        while cur is not self.dummy:  # @107
            next = cur.next  # @108
            cur.next = prev  # @109
            prev = cur  # @110
            cur = next  # @111
        self.dummy.next = prev  # @113
        return  # @114
# %%
def solve(data, s):
    return s.edit(data.initial(), data.operations())
