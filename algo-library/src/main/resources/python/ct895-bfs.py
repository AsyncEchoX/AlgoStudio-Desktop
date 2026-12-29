class Solution:  # @4 封装本题解法。
    def minDays(self, n: int) -> int:  # @5
        days = 0  # @6
        from collections import deque; queue = deque()  # @7
        seen = set()  # @8
        queue.append(n)  # @9
        seen.add(n)  # @10
        while queue:  # @11
            count = len(queue)  # @12
            for i in range(0, count):  # @13
                x = queue.popleft()  # @14
                if x == 0:  # @15
                    return days  # @16
                for d in range(1, 3 + 1):  # @18
                    if x % d == 0:  # @19
                        next = x - 1 if d == 1 else x // d  # @20
                        if next not in seen:  # @21
                            seen.add(next)  # @22
                            queue.append(next)  # @23
            days += 1  # @28
        return -1  # @30
# %%
def solve(data, s):
    a = data.range(data.num(),1,2000000000)
    return s.minDays(a)
