class Solution:  # @4 封装本题解法。
    def addNegabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:  # @5
        m = len(arr1)  # @6
        n = len(arr2)  # @7
        size = max(m, n) + 2  # @8
        digits = [0] * (size)  # @9
        first = size  # @10
        i = m - 1  # @11
        j = n - 1  # @12
        carry = 0  # @13
        while i >= 0 or j >= 0 or carry != 0:  # @14
            value = carry  # @15
            if i >= 0:  # @16
                value += arr1[i]  # @17
                i -= 1  # @18
            if j >= 0:  # @20
                value += arr2[j]  # @21
                j -= 1  # @22
            first -= 1  # @24
            digits[first] = value & 1  # @25
            carry = (value - digits[first]) // -2  # @26
        while first + 1 < size and digits[first] == 0:  # @28
            first += 1  # @29
        return digits[first:]  # @31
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
