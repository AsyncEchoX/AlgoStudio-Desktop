class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxDistance(self, pos: list[int], m: int) -> int:  # @5
        n = len(pos)  # @6
        pos.sort()  # @7
        span = pos[n - 1] - pos[0]  # @8
        lo = 1  # @9
        hi = span // (m - 1)  # @10
        while lo < hi:  # @11
            mid = lo + (hi - lo + 1) // 2  # @12
            last = pos[0]  # @13
            count = 1  # @14
            for i in range(1, n):  # @15
                if pos[i] - last >= mid:  # @16
                    last = pos[i]  # @17
                    count += 1  # @18
            if count >= m:  # @21
                lo = mid  # @22
            else:  # @24
                hi = mid - 1  # @25
        return lo  # @28
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=20,"数据尺寸无效。")
    for x in a: data.range(x,1,1000000000)
    m=data.range(data.num(),2,20)
    data.check(m<=len(a)==len(set(a)),"球数过多或位置重复。")
    return s.maxDistance(a,m)
