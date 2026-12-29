class Solution:  # @4 封装本题解法。
    def reorderLogFiles(self,logs):  # @5
        n = len(logs)  # @6
        keys = [""]*n  # @7
        order = [0]*n  # @8
        for i in range(n):  # @9
            line = logs[i]  # @10
            p = line.index(" ")  # @11
            if line[p+1]<"a":  # @12
                keys[i] = "{"  # @13
            else:  # @14
                keys[i] = line[p+1:]+chr(1)+line[:p]  # @15
            order[i] = i  # @17
        order.sort(key=lambda i:keys[i])  # @19
        out = [""]*n  # @20
        for i in range(n):  # @21
            out[i] = logs[order[i]]  # @22
        return out  # @24
# %%
def solve(data,s):
    import re
    a=data.line().split(";")
    data.check(len(a)<=15,"课堂至多 15 条日志。")
    for x in a:
        data.check(len(x)<=64 and re.fullmatch("[a-z0-9]+( [a-z]+( [a-z]+)*| [0-9]+( [0-9]+)*)",x),"日志须含标识和同类正文，使用单个空格。")
    return s.reorderLogFiles(a)
