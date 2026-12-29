class Solution:  # @4 封装解法，每次处理一组独立输入。
    def avoidFlood(self, rains: list[int]) -> list[int]:  # @5
        n = len(rains)  # @6
        out = [0] * (n)  # @7
        last = {}  # @8
        for i in range(0, n):  # @9
            lake = rains[i]  # @10
            if lake > 0:  # @11
                out[i] = -1  # @12
                if lake in last:  # @13
                    j = last[lake] + 1  # @14
                    while j < i and out[j] != 0:  # @15
                        j += 1  # @16
                    if j == i:  # @18
                        return []  # @19
                    out[j] = lake  # @21
                last[lake] = i  # @23
        for i in range(0, n):  # @26
            if out[i] == 0:  # @27
                out[i] = 1  # @28
        return out  # @31
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=24,"数据尺寸无效。")
    for x in a: data.range(x,0,1000000000)
    return s.avoidFlood(a)
