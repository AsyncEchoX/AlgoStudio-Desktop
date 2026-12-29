class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minDays(self, bloom: list[int], m: int, k: int) -> int:  # @5
        n = len(bloom)  # @6
        if m * k > n:  # @7
            return -1  # @8
        low = 1  # @10
        high = max(bloom)  # @11
        while low < high:  # @12
            day = (low + high) // 2  # @13
            made = 0  # @14
            run = 0  # @15
            for i in range(0, n):  # @16
                if bloom[i] <= day:  # @17
                    run += 1  # @18
                    if run == k:  # @19
                        made += 1  # @20
                        run = 0  # @21
                else:  # @24
                    run = 0  # @25
            if made >= m:  # @28
                high = day  # @29
            else:  # @31
                low = day + 1  # @32
        return low  # @35
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=18,"数据尺寸无效。")
    for x in a: data.range(x,1,1000)
    m=data.range(data.num(),1,18)
    k=data.range(data.num(),1,18)
    return s.minDays(a,m,k)
