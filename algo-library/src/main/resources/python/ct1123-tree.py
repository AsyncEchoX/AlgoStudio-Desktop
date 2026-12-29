class Solution:  # @4 封装本题解法。
    def reversePairs(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        a.sort()  # @8
        tree = [0] * (n + 1)  # @9
        total = 0  # @10
        for i in range(n - 1, 0 - 1, -1):  # @11
            lo = 0  # @12
            hi = n  # @13
            while lo < hi:  # @14
                mid = (lo + hi) // 2  # @15
                if 2 * a[mid] < nums[i]:  # @16
                    lo = mid + 1  # @17
                else:  # @18
                    hi = mid  # @19
            x = lo  # @22
            while x > 0:  # @23
                total += tree[x]  # @24
                x -= x & -x  # @25
            lo = 0  # @27
            hi = n  # @28
            while lo < hi:  # @29
                mid = (lo + hi) // 2  # @30
                if a[mid] < nums[i]:  # @31
                    lo = mid + 1  # @32
                else:  # @33
                    hi = mid  # @34
            x = lo + 1  # @37
            while x <= n:  # @38
                tree[x] += 1  # @39
                x += x & -x  # @40
        return total  # @43
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    return s.reversePairs(a)
