class Solution:  # @4 封装本题解法。
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        prefix = [0] * (n + 1)  # @8
        for i in range(0, n):  # @9
            prefix[i + 1] = prefix[i] + nums[i]  # @10
        keys = prefix.copy()  # @12
        keys.sort()  # @13
        bit = [0] * (n + 2)  # @14
        for r in range(0, n + 1):  # @15
            s = prefix[r]  # @16
            for mode in range(0, 3):  # @17
                bound = s  # @18
                if mode == 0:  # @19
                    bound = s - lower + 1  # @20
                if mode == 1:  # @22
                    bound = s - upper  # @23
                lo = 0  # @25
                hi = n + 1  # @26
                while lo < hi:  # @27
                    mid = (lo + hi) // 2  # @28
                    if keys[mid] < bound:  # @29
                        lo = mid + 1  # @30
                    else:  # @31
                        hi = mid  # @32
                if mode < 2:  # @35
                    p = lo  # @36
                    count = 0  # @37
                    while p > 0:  # @38
                        count += bit[p]  # @39
                        p -= p & -p  # @40
                    total += count if mode == 0 else -count  # @42
                else:  # @43
                    p = lo + 1  # @44
                    while p <= n + 1:  # @45
                        bit[p] += 1  # @46
                        p += p & -p  # @47
        return total  # @52
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    b = data.range(data.num(),-2147483648,2147483647)
    c = data.range(data.num(),-2147483648,2147483647)
    data.check(b<=c,"下界不能超过上界。")
    return s.countRangeSum(a, b, c)
