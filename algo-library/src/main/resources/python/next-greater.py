from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:  # @5
        stack = deque()  # @6
        next = {}  # @7
        for i in range(len(nums2) - 1, -1, -1):  # @8
            x = nums2[i]  # @9
            while stack and stack[-1] <= x:  # @10
                old = stack.pop()  # @11
            answer = -1 if not stack else stack[-1]  # @13
            next[x] = answer  # @14
            stack.append(x)  # @15
        ans = [0] * len(nums1)  # @17
        for i in range(len(ans)):  # @18
            ans[i] = next.get(nums1[i])  # @19
        return ans  # @21
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    seen = set()
    for x in b:
        data.check(x not in seen, "第二行元素必须互不相同")
        seen.add(x)
    for x in a:
        data.check(x in seen, "第一行须为第二行的无重复子集")
        seen.remove(x)
    return s.nextGreaterElement(a, b)
