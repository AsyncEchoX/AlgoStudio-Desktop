class Solution:  # @4 封装本题解法。
    def isPossible(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        one = 0  # @7
        two = 0  # @8
        many = 0  # @9
        i = 0  # @10
        while i < n:  # @11
            j = i + 1  # @12
            while j < n and nums[j] == nums[i]:  # @13
                j += 1  # @14
            if i > 0 and nums[i] != nums[i - 1] + 1:  # @16
                if one + two > 0:  # @17
                    return False  # @18
                many = 0  # @20
            free = j - i - one - two  # @22
            if free < 0:  # @23
                return False  # @24
            extend = min(free, many)  # @26
            many = two + extend  # @27
            two = one  # @28
            one = free - extend  # @29
            i = j  # @30
        return one + two == 0  # @32
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-1000,1000)
    data.check(a==sorted(a),"数组应非递减。")
    return s.isPossible(a)
