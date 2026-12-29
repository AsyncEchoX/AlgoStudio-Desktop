from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxQueue(self, ops: list[str]) -> list[int]:  # @5
        queue = deque()  # @6
        candidates = deque()  # @7
        ans = []  # @8
        i = 0  # @9
        while i < len(ops):  # @10
            cmd = ops[i]  # @11
            i += 1  # @12
            if cmd == "push_back":  # @13
                x = int(ops[i])  # @14
                i += 1  # @15
                queue.append(x)  # @16
                while len(candidates) > 0 and candidates[-1] < x:  # @17
                    candidates.pop()  # @18
                candidates.append(x)  # @20
                continue  # @21
            if len(queue) == 0:  # @23
                ans.append(-1)  # @24
                continue  # @25
            if cmd == "max_value":  # @27
                ans.append(candidates[0])  # @28
            else:  # @29
                head = queue[0]  # @30
                queue.popleft()  # @31
                if head == candidates[0]:  # @32
                    candidates.popleft()  # @33
                ans.append(head)  # @35
        return ans  # @38
# %%
def solve(data, s):
    ops = data.words()
    data.check(len(ops) <= 72, "指令和参数合计至多 72 项。")
    posIn = 0
    while posIn < len(ops):
        codeIn = ops[posIn]
        if codeIn == "push_back":
            data.check(posIn + 1 < len(ops), "push_back 后面需要一个整数。")
            addedIn = data.integer(ops[posIn + 1])
            data.check(-1000000 <= addedIn and addedIn <= 1000000, "入队值的绝对值不能超过一百万。")
            posIn += 2
        else:
            data.check(codeIn == "pop_front" or codeIn == "max_value", "请检查队列操作名称。")
            posIn += 1
    return s.maxQueue(ops)
