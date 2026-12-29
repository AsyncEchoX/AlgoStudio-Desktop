class Solution:  # @4 封装解法，每次处理一组独立输入。
    def constructArray(self, n: int, k: int) -> list[int]:  # @5
        out = [0] * (n)  # @6
        left = 1  # @7
        right = k + 1  # @8
        for i in range(0, k + 1):  # @9
            if i % 2 == 0:  # @10
                out[i] = left  # @11
                left += 1  # @12
            else:  # @14
                out[i] = right  # @15
                right -= 1  # @16
        for i in range(k + 1, n):  # @19
            out[i] = i + 1  # @20
        return out  # @22
# %%
def solve(data, s):
    n=data.range(data.num(),2,30)
    k=data.range(data.num(),1,29)
    data.check(k < n,"不同差值数量必须小于排列长度。")
    return s.constructArray(n,k)
