class Solution:  # @4 封装本题解法。
    def superPow(self, a: int, b: list[int]) -> int:  # @5
        n = len(b)  # @6
        base = a % 1337  # @7
        ans = 1  # @8
        digits = b.copy()  # @9
        first = 0  # @10
        while first < n:  # @11
            carry = 0  # @12
            for i in range(first, n):  # @13
                x = carry * 10 + digits[i]  # @14
                digits[i] = x // 2  # @15
                carry = x % 2  # @16
            if carry == 1:  # @18
                ans = ans * base % 1337  # @19
            base = base * base % 1337  # @21
            while first < n and digits[first] == 0:  # @22
                first += 1  # @23
        return ans  # @26
# %%
def solve(data, s):
    a = data.range(data.num(),1,2147483647)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,0,9)
    data.range(b[0],1,9)
    return s.superPow(a, b)
