from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        queue = deque()  # @6
        ans = []  # @7
        i = 0  # @8
        while i < len(ops):  # @9
            cmd = ops[i]  # @10
            if cmd == "push":  # @11
                i += 1  # @12
                old = len(queue)  # @13
                queue.append(int(ops[i]))  # @14
                for j in range(old):  # @15
                    value = queue[0]  # @16
                    queue.popleft()  # @17
                    queue.append(value)  # @18
            else:  # @20
                if cmd == "empty":  # @21
                    ans.append("true" if len(queue) == 0 else "false")  # @22
                else:  # @23
                    ans.append(str(queue[0]))  # @24
                    if cmd == "pop":  # @25
                        queue.popleft()  # @26
            i += 1  # @30
        return ans  # @32
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) <= 64, "最多 64 个指令词元。")
    size = 0
    indexIn = 0
    while indexIn < len(ops):
        cmd = ops[indexIn]
        if cmd == "push":
            indexIn += 1
            data.check(indexIn < len(ops), "push 后需要一个整数。")
            valueIn = data.integer(ops[indexIn])
            size += 1
        else:
            if cmd == "pop" or cmd == "top":
                data.check(size > 0, "栈为空时不能执行 pop 或 top。")
                if cmd == "pop":
                    size -= 1
            else:
                data.check(cmd == "empty", "仅接受 push、top、pop 和 empty。")
        indexIn += 1
    return s.simulate(ops)
