class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallest(self, a: list[int], b: list[int], k: int) -> int:  # @5
        i = 0  # @6
        j = 0  # @7
        while i < len(a) and j < len(b):  # @8
            if k == 1:  # @9
                return min(a[i], b[j])  # @10
            x = min(len(a) - i, k // 2)  # @12
            y = min(len(b) - j, k // 2)  # @13
            if a[i + x - 1] <= b[j + y - 1]:  # @14
                i += x  # @15
                k -= x  # @16
            else:  # @17
                j += y  # @18
                k -= y  # @19
        if i == len(a):  # @22
            return b[j + k - 1]  # @23
        return a[i + k - 1]  # @25
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    k = data.num()
    data.check(0 <= len(a) and len(a) <= 48, "a 长度应在 0 到 48 之间。")
    for item in a:
        data.check(-2147483648 <= item and item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。")
    for z in range(1, len(a)):
        data.check(a[z - 1] <= a[z], "输入需要非递减。")
    data.check(0 <= len(b) and len(b) <= 48, "b 长度应在 0 到 48 之间。")
    for item in b:
        data.check(-2147483648 <= item and item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。")
    for z in range(1, len(b)):
        data.check(b[z - 1] <= b[z], "输入需要非递减。")
    data.check(1 <= k and k <= len(a) + len(b), "k 需要在 1 至总元素数之间。")
    return s.kthSmallest(a, b, k)
