class Solution:  # @4 把解法和辅助方法放在同一类中。
    def swap(self, a: list[int], i: int, j: int) -> None:  # @5
        temp = a[i]  # @6
        a[i] = a[j]  # @7
        a[j] = temp  # @8

    def findKthLargest(self, nums: list[int], k: int) -> int:  # @11
        target = len(nums) - k  # @12
        lo, hi = 0, len(nums)  # @13
        random = PivotSequence(215)  # @14
        while True:  # @15
            pivot = nums[lo + random.next_index(hi - lo)]  # @16
            lt, i, gt = lo, lo, hi  # @17
            while i < gt:  # @18
                if nums[i] < pivot:  # @19
                    if i != lt:  # @20
                        self.swap(nums, i, lt)  # @21
                    lt += 1  # @23
                    i += 1  # @24
                elif nums[i] > pivot:  # @25
                    gt -= 1  # @26
                    if i != gt:  # @27
                        self.swap(nums, i, gt)  # @28
                else:  # @30
                    i += 1  # @31
            if target < lt:  # @34
                hi = lt  # @35
            elif target >= gt:  # @36
                lo = gt  # @37
            else:  # @38
                return pivot  # @39


class PivotSequence:  # @- 用固定种子复现三种语言相同的基准选择，便于逐轮比较分区。
    def __init__(self, seed):  # @- 每次调用算法都从相同种子重启，回放可重复。
        self.mask = (1 << 48) - 1  # @- 状态仅保留低 48 位，和课程使用的序列一致。
        self.state = (seed ^ 0x5DEECE66D) & self.mask  # @- 用种子设置选择基准时的初始状态。

    def next_index(self, size):  # @- 在当前候选段内生成相对下标，范围是 [0, size)。
        while True:  # @- 如果候选落在无法均分的范围内，重新取一个候选。
            self.state = (self.state * 0x5DEECE66D + 11) & self.mask  # @- 推进一次选择序列，用掩码限制状态位数。
            bits = self.state >> 17  # @- 取状态的高 31 位作为候选值。
            if size & (size - 1) == 0:  # @- 只有长度为 2 的幂时，候选空间才恰好能被段长整除。
                return (size * bits) >> 31  # @- 等比例缩小到合法的相对下标。
            index = bits % size  # @- 先按段长取余，再检查是否落在末尾不完整的一组。
            if bits - index + size <= 1 << 31:  # @- 只接受完整的分组，让各余数拥有同样多的候选。
                return index  # @- 生成成功，调用处再加上候选段的起始位置。
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '第 k 大需要非空数组')
    k = data.range(data.num(), 1, len(a))
    return s.findKthLargest(a, k)
