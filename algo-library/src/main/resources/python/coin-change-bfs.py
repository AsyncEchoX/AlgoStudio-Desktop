from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def coinChange(self, coins: list[int], amount: int) -> int:  # @5
        dist = [0] * (amount + 1)  # @6
        dist[:] = [-1] * len(dist)  # @7
        dist[0] = 0  # @8
        q = deque()  # @9
        q.append(0)  # @10
        while q:  # @11
            x = q.popleft()  # @12
            if x == amount:  # @13
                return dist[x]  # @14
            for coin in coins:  # @16
                if coin <= amount - x and dist[x + coin] == -1:  # @17
                    dist[x + coin] = dist[x] + 1  # @18
                    q.append(x + coin)  # @19
        return -1  # @23
# %%
def solve(data, s):
    coins = data.ints()
    amount = data.range(data.num(), 0, 60)
    data.check(len(coins) <= 10 and all(x > 0 for x in coins) and len(set(coins)) == len(coins), '请输入至多 10 种互不相同的正面额')
    return s.coinChange(coins, amount)
