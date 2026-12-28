from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MyQueue:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.data = deque()  # @6
            self.temp = deque()  # @7

        def push(self, x: int) -> None:  # @8
            while self.data:  # @9
                old = self.data.pop()  # @10
                self.temp.append(old)  # @11
            self.data.append(x)  # @13
            while self.temp:  # @14
                old = self.temp.pop()  # @15
                self.data.append(old)  # @16

        def pop(self) -> int:  # @19
            x = self.data.pop()  # @20
            return x  # @21

        def peek(self) -> int:  # @23
            return self.data[-1]  # @24

        def empty(self) -> bool:  # @26
            return not self.data  # @27

    def simulate(self, ops: list[str]) -> list[str]:  # @30
        q = Solution.MyQueue()  # @31
        ans = []  # @32
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i < len(ops):  # @33
            cmd = ops[i]  # @34
            if cmd == 'push':  # @35
                i += 1  # @- 更新 i，供下一步使用。
                q.push(int(ops[i]))  # @36
            elif cmd == 'pop':  # @37
                ans.append(str(q.pop()))  # @38
            elif cmd == 'peek':  # @39
                ans.append(str(q.peek()))  # @40
            else:  # @41
                ans.append(str(q.empty()).lower())  # @42
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @45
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
