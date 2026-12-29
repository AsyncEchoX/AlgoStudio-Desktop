class Solution:  # @4 封装本题解法。
    def findKthPositive(self, arr: list[int], k: int) -> int:  # @5
        answer = k  # @6
        for i in range(len(arr)):  # @7
            if arr[i] > answer:  # @8
                break  # @9
            answer += 1  # @11
        return answer  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,80)
    for i, x in enumerate(a):
        data.range(x,1,1000)
        data.check(i == 0 or x > a[i-1], "数组应严格递增。")
    return s.findKthPositive(a,data.range(data.num(),1,1000))
