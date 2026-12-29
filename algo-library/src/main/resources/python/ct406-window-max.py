from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:  # @5
        ans = [0] * (len(nums) - k + 1)  # @6
        q = deque()  # @7
        for i in range(len(nums)):  # @8
            left = i - k + 1  # @9
            if q and q[0] < left:  # @10
                expired = q.popleft()  # @11
            while q:  # @13
                j = q[-1]  # @14
                if nums[j] > nums[i]:  # @15
                    break  # @- 结束当前循环，转到循环之后。
                q.pop()  # @16
            q.append(i)  # @18
            if left >= 0:  # @19
                ans[left] = nums[q[0]]  # @20
        return ans  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    k = data.range(data.num(), 1, len(a))
    return s.maxSlidingWindow(a, k)
