from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minJumps(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        groups = {}  # @7
        for i in range(0, n):  # @8
            groups.setdefault(nums[i],[]).append(i)  # @9
        q = deque()  # @11
        dist = [0] * (n)  # @12
        dist[0] = 1  # @13
        q.append(0)  # @14
        while q:  # @15
            i = q.popleft()  # @16
            if i == n - 1:  # @17
                return dist[i] - 1  # @18
            next = []  # @20
            if i > 0:  # @21
                next.append(i-1)  # @22
            if i + 1 < n:  # @24
                next.append(i+1)  # @25
            if nums[i] in groups:  # @27
                next.extend(groups[nums[i]])  # @28
                groups.pop(nums[i])  # @29
            for j in next:  # @31
                if dist[j] == 0:  # @32
                    dist[j] = dist[i] + 1  # @33
                    q.append(j)  # @34
        return -1  # @38
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数组长度无效。")
    return s.minJumps(a)
