class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def leastInterval(self, tasks: str, n: int) -> int:  # @5
        if len(tasks) == 0:  # @6
            return 0  # @7
        freq = [0] * 26  # @9
        for task in tasks:  # @10
            freq[ord(task) - ord('A')] += 1  # @11
        maximum = 0  # @13
        kinds = 0  # @14
        for count in freq:  # @15
            if count > maximum:  # @16
                maximum = count  # @17
                kinds = 1  # @18
            else:  # @19
                if count == maximum:  # @20
                    kinds += 1  # @21
        span = (maximum - 1) * (n + 1) + kinds  # @25
        return max(len(tasks), span)  # @26
# %%
def solve(data, s):
    tasks = data.line()
    n = data.num()
    data.check(0 <= len(tasks) and len(tasks) <= 50, "tasks 长度应在 0 到 50 之间。")
    for symbol in tasks:
        data.check(symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    data.check(0 <= n and n <= 50, "n 取值为 0 至 50。")
    return s.leastInterval(tasks, n)
