class Solution:  # @4 封装解法，每次处理一组独立输入。
    def consecutiveNumbers(self, logs: list[int]) -> list[int]:  # @5
        n = len(logs)  # @6
        hits = set()  # @7
        run = 0  # @8
        for i in range(0, n):  # @9
            if i > 0 and logs[i] == logs[i - 1]:  # @10
                run += 1  # @11
            else:  # @13
                run = 1  # @14
            if run == 3:  # @16
                hits.add(logs[i])  # @17
        return sorted(hits)  # @20
# %%
def solve(data, s):
    a=data.ints()
    data.check(0<=len(a)<=40,"数组长度无效。")
    return s.consecutiveNumbers(a)
