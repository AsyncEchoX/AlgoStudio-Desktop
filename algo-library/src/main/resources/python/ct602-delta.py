class Solution:  # @4 封装解法，每次处理一组独立输入。
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:  # @5
        n = len(trips)  # @6
        delta = [0] * (31)  # @7
        for i in range(0, n):  # @8
            delta[trips[i][1]] += trips[i][0]  # @9
            delta[trips[i][2]] -= trips[i][0]  # @10
        load = 0  # @12
        for p in range(0, 31):  # @13
            load += delta[p]  # @14
            if load > capacity:  # @15
                return False  # @16
        return True  # @19
# %%
def solve(data, s):
    a = data.grid()
    k = data.range(data.num(),1,100)
    data.check(1<=len(a)<=16 and all(len(x)==3 and 1<=x[0]<=100 and 0<=x[1]<x[2]<=30 for x in a), "行程无效。")
    return s.carPooling(a,k)
