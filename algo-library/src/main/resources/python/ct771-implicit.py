from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minJumps(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        q = deque()  # @7
        dist = [0] * (n)  # @8
        dist[0] = 1  # @9
        q.append(0)  # @10
        while q:  # @11
            i = q.popleft()  # @12
            if i == n - 1:  # @13
                return dist[i] - 1  # @14
            for j in range(0, n):  # @16
                if dist[j] == 0 and (abs(i - j) == 1 or nums[i] == nums[j]):  # @17
                    dist[j] = dist[i] + 1  # @18
                    q.append(j)  # @19
        return -1  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数组长度无效。")
    return s.minJumps(a)
