from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def circularArrayLoop(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        next = [0] * (n)  # @7
        for i in range(0, n):  # @8
            j = (i + nums[i] % n + n) % n  # @9
            next[i] = -1  # @10
            if j != i and (nums[i] > 0) == (nums[j] > 0):  # @11
                next[i] = j  # @12
        degree = [0] * (n)  # @15
        for i in range(0, n):  # @16
            if next[i] >= 0:  # @17
                degree[next[i]] += 1  # @18
        left = n  # @21
        q = deque()  # @22
        for i in range(0, n):  # @23
            if degree[i] == 0:  # @24
                q.append(i)  # @25
        while q:  # @28
            u = q.popleft()  # @29
            left -= 1  # @30
            v = next[u]  # @31
            if v >= 0:  # @32
                degree[v] -= 1  # @33
                if degree[v] == 0:  # @34
                    q.append(v)  # @35
        return left > 0  # @39
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=36,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    data.check(all(a),"步数必须非零。")
    return s.circularArrayLoop(a)
