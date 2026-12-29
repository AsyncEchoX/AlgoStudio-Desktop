class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallest(self, a: list[int], b: list[int], k: int) -> int:  # @5
        low = max(0, k - len(b))  # @6
        high = min(k, len(a))  # @7
        while low < high:  # @8
            i = (low + high) // 2  # @9
            j = k - i  # @10
            if a[i] < b[j - 1]:  # @11
                low = i + 1  # @12
            else:  # @13
                high = i  # @14
        i = low  # @17
        j = k - i  # @18
        if i == 0:  # @19
            return b[j - 1]  # @20
        if j == 0:  # @22
            return a[i - 1]  # @23
        return max(a[i - 1], b[j - 1])  # @25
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
