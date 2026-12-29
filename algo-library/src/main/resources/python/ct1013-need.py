class Solution:  # @4 封装本题解法。
    def isPossible(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        base = nums[0]  # @7
        size = nums[n - 1] - base + 4  # @8
        freq = [0] * (size)  # @9
        need = [0] * (size)  # @10
        for i in range(0, n):  # @11
            freq[nums[i] - base] += 1  # @12
        for i in range(0, n):  # @14
            x = nums[i] - base  # @15
            if freq[x] > 0:  # @16
                freq[x] -= 1  # @17
                if need[x] > 0:  # @18
                    need[x] -= 1  # @19
                    need[x + 1] += 1  # @20
                else:  # @21
                    if freq[x + 1] == 0 or freq[x + 2] == 0:  # @22
                        return False  # @23
                    freq[x + 1] -= 1  # @25
                    freq[x + 2] -= 1  # @26
                    need[x + 3] += 1  # @27
        return True  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-1000,1000)
    data.check(a==sorted(a),"数组应非递减。")
    return s.isPossible(a)
