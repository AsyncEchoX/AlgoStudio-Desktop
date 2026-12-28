class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findKthLargest(self, a: list[int], k: int) -> int:  # @5
        at = len(a) - k  # @6
        return self.select(a, 0, len(a), at)  # @7

    def select(self, a: list[int], lo: int, hi: int, at: int) -> int:  # @9
        if hi - lo <= 5:  # @10
            a[lo:hi] = sorted(a[lo:hi])  # @11
            return a[at]  # @12
        m = 0  # @14
        for p in range(lo, hi, 5):  # @15
            end = min(p + 5, hi)  # @16
            a[p:end] = sorted(a[p:end])  # @17
            mid = p + (end - p) // 2  # @18
            self.swap(a, lo + m, mid)  # @19
            m += 1  # @20
        pivot = self.select(a, lo, lo + m, lo + m // 2)  # @22
        lt, i, gt = lo, lo, hi  # @23
        while i < gt:  # @24
            if a[i] < pivot:  # @25
                self.swap(a, lt, i)  # @26
                lt += 1  # @27
                i += 1  # @28
            elif a[i] > pivot:  # @29
                gt -= 1  # @30
                self.swap(a, i, gt)  # @31
            else:  # @32
                i += 1  # @33
        if at < lt:  # @36
            answer = self.select(a, lo, lt, at)  # @37
            return answer  # @38
        if at >= gt:  # @40
            answer = self.select(a, gt, hi, at)  # @41
            return answer  # @42
        return pivot  # @44

    def swap(self, a: list[int], x: int, y: int) -> None:  # @46
        v = a[x]  # @47
        a[x] = a[y]  # @48
        a[y] = v  # @49
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '第 k 大需要非空数组')
    k = data.range(data.num(), 1, len(a))
    return s.findKthLargest(a, k)
