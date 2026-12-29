class Solution:  # @4 封装解法，每次处理一组独立输入。
    def constructArray(self, n: int, k: int) -> list[int]:  # @5
        out = [0] * (n)  # @6
        for i in range(0, n):  # @7
            out[i] = i + 1  # @8
        for i in range(1, k):  # @10
            left = i  # @11
            right = n - 1  # @12
            while left < right:  # @13
                temp = out[left]  # @14
                out[left] = out[right]  # @15
                out[right] = temp  # @16
                left += 1  # @17
                right -= 1  # @18
        return out  # @21
# %%
def solve(data, s):
    n=data.range(data.num(),2,30)
    k=data.range(data.num(),1,29)
    data.check(k < n,"不同差值数量必须小于排列长度。")
    return s.constructArray(n,k)
