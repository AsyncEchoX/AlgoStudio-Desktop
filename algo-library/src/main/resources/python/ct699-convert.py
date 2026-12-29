class Solution:  # @4 封装本题解法。
    def addNegabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:  # @5
        m = len(arr1)  # @6
        n = len(arr2)  # @7
        size = max(m, n) + 2  # @8
        digits = [0] * (size)  # @9
        first = size  # @10
        a = 0  # @11
        b = 0  # @12
        for i in range(0, m):  # @13
            a = -2 * a + arr1[i]  # @14
        for j in range(0, n):  # @16
            b = -2 * b + arr2[j]  # @17
        value = a + b  # @19
        while value != 0 or first == size:  # @20
            first -= 1  # @21
            digits[first] = value & 1  # @22
            value = (value - digits[first]) // -2  # @23
        return digits[first:]  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,0,1)
    b = data.ints()
    data.range(len(b),1,48)
    for z in b:
        data.range(z,0,1)
    data.check((len(a)==1 or a[0]==1) and (len(b)==1 or b[0]==1),"禁止前导零。")
    return s.addNegabinary(a, b)
