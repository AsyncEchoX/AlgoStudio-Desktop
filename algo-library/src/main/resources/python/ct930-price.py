class Solution:  # @4 封装本题解法。
    def maxProfit(self, inventory: list[int], orders: int) -> int:  # @5
        n = len(inventory)  # @6
        total = 0  # @7
        remaining = orders  # @8
        lo = 1  # @9
        hi = 1000000000  # @10
        while lo < hi:  # @11
            mid = (lo + hi) // 2  # @12
            above = 0  # @13
            for v in inventory:  # @14
                above += max(0, v - mid)  # @15
            if above < orders:  # @17
                hi = mid  # @18
            else:  # @19
                lo = mid + 1  # @20
        for i in range(0, n):  # @23
            count = max(0, inventory[i] - lo)  # @24
            total += (inventory[i] + lo + 1) * count // 2  # @25
            remaining -= count  # @26
        total += remaining * lo  # @28
        return total % 1000000007  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    data.check(sum(a)>=b,"订单不能超出库存。")
    return s.maxProfit(a, b)
