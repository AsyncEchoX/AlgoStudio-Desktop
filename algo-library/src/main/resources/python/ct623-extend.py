class Solution:  # @4 封装本题解法。
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:  # @5
        n = len(nums)  # @6
        ans = []  # @7
        seen = set()  # @8
        paths = []  # @9
        paths.append([])  # @10
        for i in range(0, n):  # @11
            limit = len(paths)  # @12
            for j in range(0, limit):  # @13
                old = paths[j]  # @14
                fits = not old or old[-1] <= nums[i]  # @15
                if fits:  # @16
                    path = old.copy()  # @17
                    path.append(nums[i])  # @18
                    if tuple(path) not in seen:  # @19
                        seen.add(tuple(path))  # @20
                        paths.append(path)  # @21
                        if len(path) >= 2:  # @22
                            ans.append(path)  # @23
        return ans  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,9)
    for z in a:
        data.range(z,-100,100)
    return s.findSubsequences(a)
