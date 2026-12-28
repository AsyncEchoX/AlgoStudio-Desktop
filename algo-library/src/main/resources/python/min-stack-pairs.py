from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MinStack:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.st = deque()  # @6

        def push(self, x: int) -> None:  # @7
            low = x if not self.st else min(x, self.st[-1][1])  # @8
            self.st.append([x, low])  # @9

        def pop(self) -> None:  # @11
            self.st.pop()  # @12

        def top(self) -> int:  # @14
            return self.st[-1][0]  # @15

        def getMin(self) -> int:  # @17
            return self.st[-1][1]  # @18

    def simulate(self, ops: list[str]) -> list[int]:  # @21
        st = Solution.MinStack()  # @22
        ans = []  # @23
        for i in range(len(ops)):  # @24
            op = ops[i]  # @25
            if op == 'pop':  # @26
                st.pop()  # @27
            elif op == 'top':  # @28
                ans.append(st.top())  # @29
            elif op == 'min':  # @30
                ans.append(st.getMin())  # @31
            else:  # @32
                st.push(int(op))  # @33
        return ans  # @36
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
