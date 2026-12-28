from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MinStack:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.diff = deque()  # @6
            self.low = 0  # @7

        def push(self, x: int) -> None:  # @8
            if not self.diff:  # @9
                self.low = x  # @10
            d = x - self.low  # @12 用当前值减去旧最小值，差的正负决定出栈时是否需要恢复旧值。
            self.diff.append(d)  # @13
            if d < 0:  # @14
                self.low = x  # @15

        def pop(self) -> None:  # @18
            d = self.diff.pop()  # @19
            if d < 0:  # @20
                self.low -= d  # @21

        def top(self) -> int:  # @24
            d = self.diff[-1]  # @25
            return (self.low if d < 0 else self.low + d)  # @26

        def getMin(self) -> int:  # @28
            return self.low  # @29

    def simulate(self, ops: list[str]) -> list[int]:  # @32
        st = Solution.MinStack()  # @33
        ans = []  # @34
        for i in range(len(ops)):  # @35
            op = ops[i]  # @36
            if op == 'pop':  # @37
                st.pop()  # @38
            elif op == 'top':  # @39
                ans.append(st.top())  # @40
            elif op == 'min':  # @41
                ans.append(st.getMin())  # @42
            else:  # @43
                st.push(int(op))  # @44
        return ans  # @47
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
