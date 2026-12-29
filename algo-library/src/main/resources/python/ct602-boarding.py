class Solution:  # @4 封装解法，每次处理一组独立输入。
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:  # @5
        n = len(trips)  # @6
        for i in range(0, n):  # @7
            p = trips[i][1]  # @8
            load = 0  # @9
            for j in range(0, n):  # @10
                if trips[j][1] <= p and p < trips[j][2]:  # @11
                    load += trips[j][0]  # @12
            if load > capacity:  # @15
                return False  # @16
        return True  # @19
# %%
def solve(data, s):
    a = data.grid()
    k = data.range(data.num(),1,100)
    data.check(1<=len(a)<=16 and all(len(x)==3 and 1<=x[0]<=100 and 0<=x[1]<x[2]<=30 for x in a), "行程无效。")
    return s.carPooling(a,k)
