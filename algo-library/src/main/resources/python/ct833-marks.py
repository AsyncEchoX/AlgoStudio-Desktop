class Solution:  # @4 封装解法，每次处理一组独立输入。
    def circularArrayLoop(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        next = [0] * (n)  # @7
        for i in range(0, n):  # @8
            j = (i + nums[i] % n + n) % n  # @9
            next[i] = -1  # @10
            if j != i and (nums[i] > 0) == (nums[j] > 0):  # @11
                next[i] = j  # @12
        mark = [0] * (n)  # @15
        for start in range(0, n):  # @16
            tag = start + 1  # @17
            u = start  # @18
            while u >= 0 and mark[u] == 0:  # @19
                mark[u] = tag  # @20
                u = next[u]  # @21
            if u >= 0 and mark[u] == tag:  # @23
                return True  # @24
        return False  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=36,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    data.check(all(a),"步数必须非零。")
    return s.circularArrayLoop(a)
