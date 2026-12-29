class Solution:  # @4 封装本题解法。
    def minKBitFlips(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        start = 0  # @7
        for i in range(0, n):  # @8
            start |= nums[i] << i  # @9
        goal = (1 << n) - 1  # @11
        window = (1 << k) - 1  # @12
        dist = [0] * (goal + 1)  # @13
        dist = [-1] * (goal + 1)  # @14
        dist[start] = 0  # @15
        from collections import deque; queue = deque()  # @16
        queue.append(start)  # @17
        while queue:  # @18
            state = queue.popleft()  # @19
            if state == goal:  # @20
                return dist[state]  # @21
            for i in range(0, n - k + 1):  # @23
                next = state ^ (window << i)  # @24
                if dist[next] < 0:  # @25
                    dist[next] = dist[state] + 1  # @26
                    queue.append(next)  # @27
        return -1  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,0,1)
    b = data.range(data.num(),1,12)
    data.check(b<=len(a),"窗口宽度不能超过数组长度。")
    return s.minKBitFlips(a, b)
