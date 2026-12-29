class Solution:  # @4 封装本题解法。
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        length = [0] * (n)  # @9
        parent = [0] * (n)  # @10
        end = 0  # @11
        for i in range(0, n):  # @12
            length[i] = 1  # @13
            parent[i] = -1  # @14
            for j in range(0, i):  # @15
                if a[i] % a[j] == 0 and length[j] + 1 > length[i]:  # @16
                    length[i] = length[j] + 1  # @17
                    parent[i] = j  # @18
            if length[i] > length[end]:  # @21
                end = i  # @22
        size = length[end]  # @25
        answer = [0] * (size)  # @26
        for i in range(size - 1, 0 - 1, -1):  # @27
            answer[i] = a[end]  # @28
            end = parent[end]  # @29
        return answer  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,1,2000000000)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.largestDivisibleSubset(a)
