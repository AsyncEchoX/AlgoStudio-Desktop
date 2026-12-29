class Solution:  # @4 封装本题解法。
    def findSpecialInteger(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        gap = n // 4  # @7
        for part in range(1, 3 + 1):  # @8
            pos = part * n // 4  # @9
            x = arr[pos]  # @10
            lo = 0  # @11
            hi = pos  # @12
            while lo < hi:  # @13
                mid = (lo + hi) // 2  # @14
                if arr[mid] < x:  # @15
                    lo = mid + 1  # @16
                else:  # @17
                    hi = mid  # @18
            end = lo + gap  # @21
            if end < n and arr[end] == x:  # @22
                return x  # @23
        return -1  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,100000)
    data.check(a==sorted(a) and sum(4*a.count(x)>len(a) for x in set(a))==1,"需要有序数组和唯一符合条件的值。")
    return s.findSpecialInteger(a)
