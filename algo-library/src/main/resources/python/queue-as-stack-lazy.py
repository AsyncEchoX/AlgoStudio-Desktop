from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, ops: list[str]) -> list[str]:  # @5
        queue = deque()  # @6
        ans = []  # @7
        i = 0  # @8
        while i < len(ops):  # @9
            cmd = ops[i]  # @10
            i += 1  # @11
            if cmd == "push":  # @12
                queue.append(int(ops[i]))  # @13
                i += 1  # @14
                continue  # @15
            if cmd == "empty":  # @17
                ans.append("true" if len(queue) == 0 else "false")  # @18
                continue  # @19
            count = len(queue) - 1  # @21
            for j in range(count):  # @22
                first = queue[0]  # @23
                queue.popleft()  # @24
                queue.append(first)  # @25
            top = queue[0]  # @27
            queue.popleft()  # @28
            ans.append(str(top))  # @29
            if cmd == "top":  # @30
                queue.append(top)  # @31
        return ans  # @34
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
