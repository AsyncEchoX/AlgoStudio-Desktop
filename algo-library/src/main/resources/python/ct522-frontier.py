from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minJump(self, jump: list[int]) -> int:  # @5
        n = len(jump)  # @6
        dist = [0] * (n)  # @7
        dist[0] = 1  # @8
        q = deque()  # @9
        q.append(0)  # @10
        left = 1  # @11
        while q:  # @12
            i = q.popleft()  # @13
            right = i + jump[i]  # @14
            if right >= n:  # @15
                return dist[i]  # @16
            if dist[right] == 0:  # @18
                dist[right] = dist[i] + 1  # @19
                q.append(right)  # @20
            while left < i:  # @22
                if dist[left] == 0:  # @23
                    dist[left] = dist[i] + 1  # @24
                    q.append(left)  # @25
                left += 1  # @27
        return -1  # @30
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 16)
    for x in a:
        data.range(x, 1, 100)
    return s.minJump(a)
