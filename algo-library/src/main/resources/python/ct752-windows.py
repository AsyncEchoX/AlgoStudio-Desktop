class Solution:  # @4 封装解法，每次处理一组独立输入。
    def consecutiveNumbers(self, logs: list[int]) -> list[int]:  # @5
        n = len(logs)  # @6
        hits = []  # @7
        for i in range(2, n):  # @8
            if logs[i] == logs[i - 1] and logs[i] == logs[i - 2]:  # @9
                hits.append(logs[i])  # @10
        hits.sort()  # @13
        out = []  # @14
        for x in hits:  # @15
            if not out or out[-1] != x:  # @16
                out.append(x)  # @17
        return out  # @20
# %%
def solve(data, s):
    a=data.ints()
    data.check(0<=len(a)<=40,"数组长度无效。")
    return s.consecutiveNumbers(a)
