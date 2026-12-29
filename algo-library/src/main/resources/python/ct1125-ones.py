class Solution:  # @4 封装本题解法。
    def threeEqualParts(self, arr: list[int]) -> list[int]:  # @5
        n = len(arr)  # @6
        ans = [-1, -1]  # @7
        count = 0  # @8
        for i in range(0, n):  # @9
            count += arr[i]  # @10
        if count == 0:  # @12
            ans[0] = 0  # @13
            ans[1] = 2  # @14
            return ans  # @15
        if count % 3 != 0:  # @17
            return ans  # @18
        target = count // 3  # @20
        start = [0] * (3)  # @21
        seen = 0  # @22
        for i in range(0, n):  # @23
            if arr[i] == 1:  # @24
                if seen % target == 0:  # @25
                    start[seen // target] = i  # @26
                seen += 1  # @28
        size = n - start[2]  # @31
        if start[0] + size > start[1] or start[1] + size > start[2]:  # @32
            return ans  # @33
        for d in range(0, size):  # @35
            bit = arr[start[2] + d]  # @36
            if arr[start[0] + d] != bit or arr[start[1] + d] != bit:  # @37
                return ans  # @38
        ans[0] = start[0] + size - 1  # @41
        ans[1] = start[1] + size  # @42
        return ans  # @43
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,80)
    for z in a:
        data.range(z,0,1)
    return s.threeEqualParts(a)
