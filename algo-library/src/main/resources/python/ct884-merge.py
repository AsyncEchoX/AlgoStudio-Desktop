class Solution:  # @4 封装本题解法。
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:  # @5
        n = len(arr)  # @6
        mod = 1000000007  # @7
        block = [0] * (4)  # @8
        for i in range(0, n):  # @9
            block[0] += arr[i]  # @10
            block[1] = max(block[1], block[0])  # @11
            block[2] = max(0, block[2] + arr[i])  # @12
            block[3] = max(block[3], block[2])  # @13
        acc = [0] * (4)  # @15
        while k > 0:  # @16
            first = 0 if k % 2 == 1 else 1  # @17
            for phase in range(first, 1 + 1):  # @18
                left = acc if phase == 0 else block  # @19
                next = [0] * (4)  # @20
                next[0] = left[0] + block[0]  # @21
                next[1] = max(left[1], left[0] + block[1])  # @22
                next[2] = max(block[2], block[0] + left[2])  # @23
                next[3] = max(max(left[3], block[3]), left[2] + block[1])  # @24
                if phase == 0:  # @25
                    acc = next  # @26
                else:  # @27
                    block = next  # @28
            k //= 2  # @31
        best = acc[3]  # @33
        return best % mod  # @34
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-10000,10000)
    b = data.range(data.num(),1,100000)
    return s.kConcatenationMaxSum(a, b)
