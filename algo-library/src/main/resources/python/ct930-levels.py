class Solution:  # @4 封装本题解法。
    def maxProfit(self, inventory: list[int], orders: int) -> int:  # @5
        n = len(inventory)  # @6
        total = 0  # @7
        remaining = orders  # @8
        a = inventory.copy()  # @9
        a.sort()  # @10
        for i in range(n - 1, 0 - 1, -1):  # @11
            top = a[i]  # @12
            lower = a[i - 1] if i > 0 else 0  # @13
            count = n - i  # @14
            take = min(remaining, (top - lower) * count)  # @15
            rows = take // count  # @16
            low = top - rows  # @17
            total += (top + low + 1) * rows // 2 * count  # @18
            total += take % count * low  # @19
            remaining -= take  # @20
            if remaining == 0:  # @21
                break  # @22
        return total % 1000000007  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    data.check(sum(a)>=b,"订单不能超出库存。")
    return s.maxProfit(a, b)
