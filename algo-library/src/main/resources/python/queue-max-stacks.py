class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxQueue(self, ops: list[str]) -> list[int]:  # @5
        inStack = []  # @6
        outStack = []  # @7
        ans = []  # @8
        i = 0  # @9
        while i < len(ops):  # @10
            cmd = ops[i]  # @11
            i += 1  # @12
            if cmd == "push_back":  # @13
                x = int(ops[i])  # @14
                i += 1  # @15
                bestIn = x if len(inStack) == 0 else max(x, inStack[-1][1])  # @16
                inStack.append([x, bestIn])  # @17
                continue  # @18
            if len(inStack) == 0 and len(outStack) == 0:  # @20
                ans.append(-1)  # @21
                continue  # @22
            if cmd == "pop_front":  # @24
                if len(outStack) == 0:  # @25
                    while len(inStack) > 0:  # @26
                        value = inStack[-1][0]  # @27
                        inStack.pop()  # @28
                        bestOut = value if len(outStack) == 0 else max(value, outStack[-1][1])  # @29
                        outStack.append([value, bestOut])  # @30
                ans.append(outStack[-1][0])  # @33
                outStack.pop()  # @34
                continue  # @35
            if len(outStack) == 0:  # @37
                ans.append(inStack[-1][1])  # @38
            else:  # @39
                best = outStack[-1][1]  # @40
                if len(inStack) > 0:  # @41
                    best = max(best, inStack[-1][1])  # @42
                ans.append(best)  # @44
        return ans  # @47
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
