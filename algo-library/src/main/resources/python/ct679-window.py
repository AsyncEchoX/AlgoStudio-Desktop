class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:  # @5
        n = len(nums)  # @6
        window = set()  # @7
        for i in range(0, n):  # @8
            if i > k:  # @9
                window.remove(nums[i-k-1])  # @10
            if nums[i] in window:  # @12
                return True  # @13
            window.add(nums[i])  # @15
        return False  # @17
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=40,"长度无效。")
    return s.containsNearbyDuplicate(a,data.range(data.num(),0,100000))
