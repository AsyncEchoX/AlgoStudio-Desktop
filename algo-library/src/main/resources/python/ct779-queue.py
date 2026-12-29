from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def duplicateZeros(self, nums: list[int]) -> None:  # @5
        n = len(nums)  # @6
        q = deque()  # @7
        for i in range(0, n):  # @8
            x = nums[i]  # @9
            q.append(x)  # @10
            if x == 0:  # @11
                q.append(0)  # @12
            nums[i] = q.popleft()  # @14
        return  # @16
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=32,"数组长度无效。")
    for x in a: data.range(x,0,9)
    s.duplicateZeros(a)
    return a
