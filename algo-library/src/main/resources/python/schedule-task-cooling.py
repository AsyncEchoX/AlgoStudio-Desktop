from collections import deque  # @- 导入本题使用的标准库工具。
import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def leastInterval(self, tasks: str, n: int) -> int:  # @5
        if len(tasks) == 0:  # @6
            return 0  # @7
        freq = [0] * 26  # @9
        for task in tasks:  # @10
            freq[ord(task) - ord('A')] += 1  # @11
        ready = []  # @13
        for count in freq:  # @14
            if count > 0:  # @15
                heapq.heappush(ready, -count)  # @16
        cooling = deque()  # @19
        clock = 0  # @20
        while len(ready) > 0 or len(cooling) > 0:  # @21
            if len(ready) == 0:  # @22
                clock = max(clock, cooling[0][0])  # @23
            while len(cooling) > 0 and cooling[0][0] <= clock:  # @25
                item = cooling[0]  # @26
                cooling.popleft()  # @27
                heapq.heappush(ready, -item[1])  # @28
            remain = -ready[0] - 1  # @30
            heapq.heappop(ready)  # @31
            clock += 1  # @32
            if remain > 0:  # @33
                cooling.append([clock + n, remain])  # @34
        return clock  # @37
# %%
def solve(data, s):
    tasks = data.line()
    n = data.num()
    data.check(0 <= len(tasks) and len(tasks) <= 50, "tasks 长度应在 0 到 50 之间。")
    for symbol in tasks:
        data.check(symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    data.check(0 <= n and n <= 50, "n 取值为 0 至 50。")
    return s.leastInterval(tasks, n)
