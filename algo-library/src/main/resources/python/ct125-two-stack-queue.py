from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MyQueue:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.inbox = deque()  # @6
            self.outbox = deque()  # @7

        def push(self, x: int) -> None:  # @9
            self.inbox.append(x)  # @10

        def prepare(self) -> None:  # @13
            if not self.outbox:  # @14
                while self.inbox:  # @15
                    x = self.inbox.pop()  # @16
                    self.outbox.append(x)  # @17

        def pop(self) -> int:  # @22
            self.prepare()  # @23
            x = self.outbox.pop()  # @24
            return x  # @25

        def peek(self) -> int:  # @28
            self.prepare()  # @29
            return self.outbox[-1]  # @30

        def empty(self) -> bool:  # @33
            return not self.inbox and not self.outbox  # @34

    def simulate(self, ops: list[str]) -> list[str]:  # @38
        q = Solution.MyQueue()  # @39
        ans = []  # @40
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(ops):  # @41
            cmd = ops[i]  # @42
            if cmd == 'push':  # @43
                i += 1  # @- 更新 i，供下一步使用。
                q.push(int(ops[i]))  # @44
            elif cmd == 'pop':  # @45
                ans.append(str(q.pop()))  # @46
            elif cmd == 'peek':  # @47
                ans.append(str(q.peek()))  # @48
            else:  # @49
                ans.append(str(q.empty()).lower())  # @50
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @53
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 64, '最多 64 个词元')
    count = 0
    i = 0
    while i < len(a):
        cmd = a[i]
        if cmd == 'push':
            i += 1
            data.check(i < len(a), 'push 后需要一个整数')
            data.integer(a[i])
            count += 1
        elif cmd == 'pop' or cmd == 'peek':
            data.check(count > 0, '不能读取空队列')
            if cmd == 'pop':
                count -= 1
        else:
            data.check(cmd == 'empty', '未知指令')
        i += 1
    return s.simulate(a)
