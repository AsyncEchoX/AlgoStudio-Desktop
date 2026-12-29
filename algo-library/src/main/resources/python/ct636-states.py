from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumJumps(self, forbidden: list[int], a: int, b: int, x: int) -> int:  # @5
        limit = x + a + b  # @6
        for p in forbidden:  # @7
            limit = max(limit, p + a + b)  # @8
        ban = [0] * (limit + 1)  # @10
        for p in forbidden:  # @11
            ban[p] = 1  # @12
        size = 2 * (limit + 1)  # @14
        dist = [0] * (size)  # @15
        dist[0] = 1  # @16
        q = deque()  # @17
        q.append(0)  # @18
        while q:  # @19
            id = q.popleft()  # @20
            steps = dist[id] - 1  # @21
            pos = id // 2  # @22
            if pos == x:  # @23
                return steps  # @24
            for d in range(0, 2):  # @26
                if d == 0 or id % 2 == 0:  # @27
                    p = pos + a if d == 0 else pos - b  # @28
                    if p >= 0 and p <= limit and ban[p] == 0:  # @29
                        to = 2 * p + d  # @30
                        if dist[to] == 0:  # @31
                            dist[to] = steps + 2  # @32
                            q.append(to)  # @33
        return -1  # @39
# %%
def solve(data, s):
    f=data.ints()
    a,b,x = data.range(data.num(),1,10),data.range(data.num(),1,10),data.range(data.num(),0,20)
    data.check(len(f)<=10 and len(set(f))==len(f),"禁区列表无效。")
    for i in f: data.check(1<=i<=20 and i!=x,"禁区位置无效。")
    return s.minimumJumps(f,a,b,x)
