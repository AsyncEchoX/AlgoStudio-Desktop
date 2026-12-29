class Solution:  # @4 封装本题解法。
    def findLengthOfShortestSubarray(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        pre = [0] * (n + 1)  # @7
        suf = [0] * (n + 1)  # @8
        pre[0] = 1  # @9
        suf[n] = 1  # @10
        for i in range(0, n):  # @11
            if i == 0 or arr[i - 1] <= arr[i]:  # @12
                pre[i + 1] = pre[i]  # @13
            j = n - 1 - i  # @15
            if j == n - 1 or arr[j] <= arr[j + 1]:  # @16
                suf[j] = suf[j + 1]  # @17
        lo = 0  # @20
        hi = n - 1  # @21
        while lo < hi:  # @22
            mid = (lo + hi) // 2  # @23
            ok = False  # @24
            for i in range(0, n - mid + 1):  # @25
                j = i + mid  # @26
                join = i == 0 or j == n or arr[i - 1] <= arr[j]  # @27
                if pre[i] == 1 and suf[j] == 1 and join:  # @28
                    ok = True  # @29
                    break  # @30
            if ok:  # @33
                hi = mid  # @34
            else:  # @35
                lo = mid + 1  # @36
        return lo  # @39
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,1000000000)
    return s.findLengthOfShortestSubarray(a)
