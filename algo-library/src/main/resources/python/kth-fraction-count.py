class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:  # @5
        scale = 1000000000  # @6
        low = 0  # @7
        high = scale  # @8
        while low < high:  # @9
            mid = low + (high - low) // 2  # @10
            size = 0  # @11
            count = 0  # @12
            for j in range(1, len(arr)):  # @13
                while size < j and arr[size] * scale <= mid * arr[j]:  # @14
                    size += 1  # @15
                count += size  # @17
            if count >= k:  # @19
                high = mid  # @20
            else:  # @21
                low = mid + 1  # @22
        size = 0  # @25
        top = 0  # @26
        bottom = 1  # @27
        for j in range(1, len(arr)):  # @28
            while size < j and arr[size] * scale <= low * arr[j]:  # @29
                size += 1  # @30
            if size > 0 and arr[size - 1] * bottom > top * arr[j]:  # @32
                top = arr[size - 1]  # @33
                bottom = arr[j]  # @34
        return [top, bottom]  # @37
# %%
def solve(data, s):
    arr = data.ints()
    k = data.num()
    data.check(2 <= len(arr) and len(arr) <= 14, "arr 长度应在 2 到 14 之间。")
    for item in arr:
        data.check(1 <= item and item <= 30000, "arr 每个值应在 1 至 30000 之间。")
    for z in range(1, len(arr)):
        data.check(arr[z - 1] < arr[z], "输入需要严格递增。")
    data.check(arr[0] == 1, "第一项应为 1。")
    for zIn in range(1, len(arr)):
        dIn = 2
        while dIn * dIn <= arr[zIn]:
            data.check(arr[zIn] % dIn != 0, "除首项外必须都是素数。")
            dIn += 1
    data.check(1 <= k and k <= len(arr) * (len(arr) - 1) // 2, "k 不得超过可构造的分数个数。")
    return s.kthSmallestPrimeFraction(arr, k)
