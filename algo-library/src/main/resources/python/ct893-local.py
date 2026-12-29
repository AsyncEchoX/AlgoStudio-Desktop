class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isSelfCrossing(self, distance: list[int]) -> bool:  # @5
        n = len(distance)  # @6
        for i in range(3, n):  # @7
            a = distance[i - 0]  # @8
            b = distance[i - 1]  # @9
            c = distance[i - 2]  # @10
            d = distance[i - 3]  # @11
            if a >= c and b <= d:  # @12
                return True  # @13
            if i >= 4:  # @15
                e = distance[i - 4]  # @16
                if b == d and a + e >= c:  # @17
                    return True  # @18
                if i >= 5:  # @20
                    f = distance[i - 5]  # @21
                    if c >= e and a + e >= c and b <= d and b + f >= d:  # @22
                        return True  # @23
        return False  # @28
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,2147483647)
    return s.isSelfCrossing(a)
