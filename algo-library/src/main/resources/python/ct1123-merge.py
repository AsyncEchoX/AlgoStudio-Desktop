class Solution:  # @4 封装本题解法。
    def reversePairs(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = nums.copy()  # @7
        tmp = [0] * (n)  # @8
        width = 1  # @9
        total = 0  # @10
        while width < n:  # @11
            l = 0  # @12
            while l < n:  # @13
                mid = min(n, l + width)  # @14
                r = min(n, mid + width)  # @15
                p = mid  # @16
                for i in range(l, mid):  # @17
                    while p < r and a[i] > 2 * a[p]:  # @18
                        p += 1  # @19
                    total += p - mid  # @21
                x = l  # @23
                y = mid  # @24
                for k in range(l, r):  # @25
                    if x < mid and (y >= r or a[x] <= a[y]):  # @26
                        tmp[k] = a[x]  # @27
                        x += 1  # @28
                    else:  # @29
                        tmp[k] = a[y]  # @30
                        y += 1  # @31
                l = r  # @34
            old = a  # @36
            a = tmp  # @37
            tmp = old  # @38
            width *= 2  # @39
        return total  # @41
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    return s.reversePairs(a)
