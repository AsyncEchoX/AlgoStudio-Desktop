class Solution:  # @4 封装解法，每次处理一组独立输入。
    def poorPigs(self, buckets: int, die: int, total: int) -> int:  # @5
        rounds = total // die  # @6
        pigs = 0  # @7
        capacity = 1  # @8
        states = rounds + 1  # @9
        while capacity < buckets:  # @10
            pigs += 1  # @11
            capacity *= states  # @12
        return pigs  # @14
# %%
def solve(data, s):
    b=data.range(data.num(),1,1000)
    d=data.range(data.num(),1,100)
    t=data.range(data.num(),d,100)
    return s.poorPigs(b,d,t)
