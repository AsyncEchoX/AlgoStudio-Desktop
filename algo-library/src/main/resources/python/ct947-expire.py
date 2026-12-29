class Solution:  # @4 封装本题解法。
    def minKBitFlips(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        expire = [0] * (n + 1)  # @7
        flip = 0  # @8
        total = 0  # @9
        for i in range(0, n):  # @10
            flip ^= expire[i]  # @11
            value = nums[i] ^ flip  # @12
            if value == 0:  # @13
                if i + k > n:  # @14
                    return -1  # @15
                flip ^= 1  # @17
                expire[i + k] = 1  # @18
                total += 1  # @19
        return total  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,0,1)
    b = data.range(data.num(),1,12)
    data.check(b<=len(a),"窗口宽度不能超过数组长度。")
    return s.minKBitFlips(a, b)
