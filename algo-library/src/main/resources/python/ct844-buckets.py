class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsNearbyAlmostDuplicate(self, nums: list[int], k: int, t: int) -> bool:  # @5
        n = len(nums)  # @6
        width = t + 1  # @7
        box = {}  # @8
        for i in range(0, n):  # @9
            x = nums[i] + 2147483648  # @10
            id = x // width  # @11
            for d in range(-1, 2):  # @12
                key = id + d  # @13
                if key in box:  # @14
                    diff = abs(x - box[key])  # @15
                    if diff <= t:  # @16
                        return True  # @17
            box[id] = x  # @21
            if i >= k:  # @22
                gone = (nums[i - k] + 2147483648) // width  # @23
                del box[gone]  # @24
        return False  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    k=data.range(data.num(),0,2147483647)
    t=data.range(data.num(),0,2147483647)
    return s.containsNearbyAlmostDuplicate(a,k,t)
