class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthLargest(self, k: int, initial: list[int], stream: list[int]) -> list[int]:  # @5
        best = []  # @6
        result = []  # @7
        for i in range(len(initial) + len(stream)):  # @8
            value = initial[i] if i < len(initial) else stream[i - len(initial)]  # @9
            left = 0  # @10
            right = len(best)  # @11
            while left < right:  # @12
                mid = (left + right) // 2  # @13
                if best[mid] > value:  # @14
                    left = mid + 1  # @15
                else:  # @16
                    right = mid  # @17
            if left < k:  # @20
                best.insert(left, value)  # @21
                if len(best) > k:  # @22
                    best.pop()  # @23
            if i >= len(initial):  # @26
                result.append(best[k - 1])  # @27
        return result  # @30
# %%
def solve(data, s):
    k = data.num()
    initial = data.ints()
    stream = data.ints()
    data.check(0 <= len(initial) and len(initial) <= 24, "initial 长度应在 0 到 24 之间。")
    for item in initial:
        data.check(-2147483648 <= item and item <= 2147483647, "initial 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(0 <= len(stream) and len(stream) <= 30, "stream 长度应在 0 到 30 之间。")
    for item in stream:
        data.check(-2147483648 <= item and item <= 2147483647, "stream 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= len(initial) + 1, "k 至少为 1，第一次新增后要能确定第 k 大。")
    return s.kthLargest(k, initial, stream)
