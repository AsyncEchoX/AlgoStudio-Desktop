class Solution:  # @4 封装本题解法。
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:  # @5
        n = len(nums)  # @6
        ans = []  # @7
        seen = set()  # @8
        for mask in range(1, (1 << n)):  # @9
            path = []  # @10
            ok = True  # @11
            for i in range(0, n):  # @12
                if (mask & (1 << i)) != 0:  # @13
                    if path and path[-1] > nums[i]:  # @14
                        ok = False  # @15
                    path.append(nums[i])  # @17
            valid = ok and len(path) >= 2  # @20
            if valid and tuple(path) not in seen:  # @21
                seen.add(tuple(path))  # @22
                ans.append(path)  # @23
        return ans  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,9)
    for z in a:
        data.range(z,-100,100)
    return s.findSubsequences(a)
