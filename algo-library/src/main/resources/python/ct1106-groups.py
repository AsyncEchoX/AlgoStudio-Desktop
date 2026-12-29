class Solution:  # @4 封装解法，每次处理一组独立输入。
    def poorPigs(self, buckets: int, die: int, total: int) -> int:  # @5
        rounds = total // die  # @6
        pigs = 0  # @7
        capacity = 1  # @8
        ways = [0] * (11)  # @9
        ways[0] = 1  # @10
        while capacity < buckets:  # @11
            pigs += 1  # @12
            capacity = 1  # @13
            for step in range(0, pigs):  # @14
                k = pigs - step  # @15
                ways[k] += ways[k - 1] * rounds  # @16
                capacity += ways[k]  # @17
        return pigs  # @20
# %%
def solve(data, s):
    b=data.range(data.num(),1,1000)
    d=data.range(data.num(),1,100)
    t=data.range(data.num(),d,100)
    return s.poorPigs(b,d,t)
