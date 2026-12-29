from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MinStack:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.data = deque()  # @6
            self.mins = deque()  # @7

        def push(self, x: int) -> None:  # @9
            self.data.append(x)  # @10
            low = x if not self.mins else min(x, self.mins[-1])  # @11
            self.mins.append(low)  # @12

        def pop(self) -> None:  # @15
            self.data.pop()  # @16
            self.mins.pop()  # @17

        def top(self) -> int:  # @20
            return self.data[-1]  # @21

        def getMin(self) -> int:  # @24
            return self.mins[-1]  # @25

    def simulate(self, ops: list[str]) -> list[int]:  # @29
        stack = Solution.MinStack()  # @30
        ans = []  # @31
        for i in range(len(ops)):  # @32
            op = ops[i]  # @33
            match op:  # @34
                case 'pop':  # @- 匹配当前操作后执行该分支。
                    stack.pop()  # @35
                case 'top':  # @36
                    ans.append(stack.top())  # @37
                case 'min':  # @39
                    ans.append(stack.getMin())  # @40
                case _:  # @- 匹配当前操作后执行该分支。
                    stack.push(int(op))  # @42
        return ans  # @46
# %%
def solve(data, s):
    ops = data.words()
    depth = 0
    for op in ops:
        if op == 'pop' or op == 'min' or op == 'top':
            data.check(depth > 0, '空栈不能执行 ' + op)
            if op == 'pop':
                depth -= 1
        else:
            try:
                data.integer(op)
            except ValueError:
                raise ValueError('只允许整数、pop、top 和 min')
            depth += 1
    return s.simulate(ops)
