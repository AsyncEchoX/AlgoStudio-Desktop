class Solution:  # @4 封装本题解法。
    def findKthPositive(self, arr: list[int], k: int) -> int:  # @5
        left, right = 0, len(arr)  # @6
        while left < right:  # @7
            mid = left + (right - left) // 2  # @8
            missing = arr[mid] - mid - 1  # @9
            if missing < k:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        return k + left  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,80)
    for i, x in enumerate(a):
        data.range(x,1,1000)
        data.check(i == 0 or x > a[i-1], "数组应严格递增。")
    return s.findKthPositive(a,data.range(data.num(),1,1000))
