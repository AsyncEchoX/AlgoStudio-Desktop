from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def edit(self, a: list[int], ops: list[list[str]]) -> list[int]:  # @5
        q = deque()  # @6
        for x in a:  # @7
            q.append(x)  # @8
        for i in range(len(ops)):  # @10
            op = ops[i]  # @11
            cmd = op[0]  # @12
            write = cmd == 'first' or cmd == 'last'  # @13
            if len(op) != (2 if write else 1):  # @14
                raise ValueError('命令参数个数不对')  # @- 输入校验未通过，命令参数个数不对。
            if write and len(q) == 64:  # @15
                raise ValueError('最多保留 64 项')  # @- 输入校验未通过，最多保留 64 项。
            if not write and not q:  # @16
                raise ValueError('双端队列为空，先加入元素')  # @- 输入校验未通过，双端队列为空，先加入元素。
            if cmd == 'last':  # @17
                value = int(op[1])  # @18
                q.append(value)  # @19
            elif cmd == 'first':  # @21
                value = int(op[1])  # @22
                q.appendleft(value)  # @23
            elif cmd == 'popfirst':  # @25
                value = q[0]  # @26
                q.popleft()  # @27
            elif cmd == 'poplast':  # @29
                value = q[-1]  # @30
                q.pop()  # @31
            elif cmd == 'front':  # @33
                value = q[0]  # @34
            elif cmd == 'back':  # @36
                value = q[-1]  # @37
            else:  # @39
                raise ValueError('未知操作 ' + cmd)  # @40
        return list(q)  # @43
# %%
def solve(data, s):
    return s.edit(data.initial(), data.operations())
