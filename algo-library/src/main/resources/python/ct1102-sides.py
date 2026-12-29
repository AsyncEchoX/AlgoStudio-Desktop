class Solution:  # @4 封装本题解法。
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:  # @5
        n = len(nums)  # @6
        m = n - k + 1  # @7
        sum = [0] * (m)  # @8
        value = 0  # @9
        for i in range(0, n):  # @10
            value += nums[i]  # @11
            if i >= k:  # @12
                value -= nums[i - k]  # @13
            if i >= k - 1:  # @15
                sum[i - k + 1] = value  # @16
        left = [0] * (m)  # @19
        right = [0] * (m)  # @20
        for i in range(1, m):  # @21
            left[i] = left[i - 1]  # @22
            if sum[i] > sum[left[i]]:  # @23
                left[i] = i  # @24
        right[m - 1] = m - 1  # @27
        for i in range(m - 2, 0 - 1, -1):  # @28
            right[i] = right[i + 1]  # @29
            if sum[i] >= sum[right[i]]:  # @30
                right[i] = i  # @31
        ans = [0] * (3)  # @34
        best = -1  # @35
        for j in range(k, m - k):  # @36
            a = left[j - k]  # @37
            b = right[j + k]  # @38
            score = sum[a] + sum[j] + sum[b]  # @39
            if score > best:  # @40
                best = score  # @41
                ans[0] = a  # @42
                ans[1] = j  # @43
                ans[2] = b  # @44
        return ans  # @47
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,100)
    for z in a:
        data.range(z,1,65535)
    b = data.range(data.num(),1,33)
    data.check(3*b<=len(a),"需要容纳三个窗口。")
    return s.maxSumOfThreeSubarrays(a, b)
